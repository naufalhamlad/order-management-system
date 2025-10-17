from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q, Count
from .models import Client, Order
from .forms import ClientForm, OrderForm
import csv
from django.http import HttpResponse

# dashboard view
@login_required
def dashboard(request):
    total_clients = Client.objects.count()
    total_orders = Order.objects.count()

    # count orders by status
    order_status = Order.objects.values('status').annotate(count=Count('id'))
    status_counts = {stat['status']: stat['count'] for stat in order_status}
    
    context = {
        'total_clients': total_clients,
        'total_orders': total_orders,
        'pending_orders': status_counts.get('pending', 0),
        'in_progress_orders': status_counts.get('in_progress', 0),
        'completed_orders': status_counts.get('completed', 0),
    }
    return render(request, 'orders/dashboard.html', context)

@login_required
def export_clients_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="clients.csv"'
    writer = csv.writer(response)
    writer.writerow(['Name', 'Email', 'Phone', 'Company', 'Created At'])

    queryset = Client.objects.all()
    search_query = request.GET.get('search', '')
    if search_query:
        queryset = queryset.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(company__icontains=search_query)
        )

    clients = queryset.values_list('name', 'email', 'phone', 'company', 'created_at')
    for client in clients:
        writer.writerow(client)
    return response
@login_required
def export_orders_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="orders.csv"'
    writer = csv.writer(response)
    writer.writerow(['Title', 'Client', 'Amount', 'Status', 'Created By', 'Created At'])

    # get filtered orders
    queryset = Order.objects.select_related('client', 'created_by')

    status_filter = request.GET.get('status', '')
    if status_filter:
        queryset = queryset.filter(status=status_filter)

    client_filter = request.GET.get('client', '')
    if client_filter:
        queryset = queryset.filter(client__id=client_filter)

    orders = queryset.values_list('title', 'client__name', 'amount', 'status', 'created_by__username', 'created_at')
    for order in orders:
        writer.writerow(order)
    
    return response

# client views

class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = 'orders/client_list.html'
    context_object_name = 'clients'
    paginate_by = 10

    def get_queryset(self):
        queryset = Client.objects.all().order_by('-created_at')
        search_query = self.request.GET.get('search', '')

        if search_query:
            queryset = queryset.filter(
                Q(name__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(company__icontains=search_query)
            )
        return queryset
    
class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'orders/client_form.html'
    success_url = reverse_lazy('client_list')

class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'orders/client_form.html'
    success_url = reverse_lazy('client_list')

class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = 'orders/client_confirm_delete.html'
    success_url = reverse_lazy('client_list')

    def get_queryset(self):
        queryset = super().get_queryset()
        # only admin can delete
        if not self.request.user.is_superuser:
            queryset = queryset.none()
        return queryset
    
# order views
class OrderListView(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'orders/order_list.html'
    context_object_name = 'orders'
    paginate_by = 10

    def get_queryset(self):
        queryset = Order.objects.select_related('client', 'created_by').order_by('-created_at')
        # filter by status
        status_filter = self.request.GET.get('status', '')
        if status_filter:
            queryset = queryset.filter(status=status_filter)

        # filter by client
        client_filter = self.request.GET.get('client', '')
        if client_filter:
            queryset = queryset.filter(client__id=client_filter)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['clients'] = Client.objects.all()
        context['status_choices'] = Order.STATUS_CHOICES
        return context
    
class OrderCreateView(LoginRequiredMixin, CreateView):
    model = Order
    form_class = OrderForm
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('order_list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)

class OrderUpdateView(LoginRequiredMixin, UpdateView):
    model = Order
    form_class = OrderForm
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('order_list')

    def get_queryset(self):
        queryset = super().get_queryset()
        # non admin users can only edit their own orders
        if not self.request.user.is_superuser:
            queryset = queryset.filter(created_by=self.request.user)
        return queryset
    
class OrderDeleteView(LoginRequiredMixin, DeleteView):
    model = Order
    template_name = 'orders/order_confirm_delete.html'
    success_url = reverse_lazy('order_list')

    def get_queryset(self):
        queryset = super().get_queryset()
        # only admin can delete
        if not self.request.user.is_superuser:
            queryset = queryset.none()
        return queryset