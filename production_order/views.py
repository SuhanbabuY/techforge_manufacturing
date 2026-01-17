from django.shortcuts import render
from django.views.generic import  ListView,  CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import production_order
from .forms import ProductionOrderForm


class ProductionOrderListView(ListView):
    model = production_order
    template_name = 'production_order/production_order_list.html'
    context_object_name = 'production_orders'
class ProductionOrderCreateView(CreateView):
    model = production_order
    form_class = ProductionOrderForm
    template_name = 'production_order/production_order_form.html'
    success_url = reverse_lazy('production_order_list')
  
  
class ProductionOrderUpdateView(UpdateView):
    model = production_order
    form_class = ProductionOrderForm
    template_name = 'production_order/production_order_form.html'
    success_url = reverse_lazy('production_order_list')
    
    
class ProductionOrderDeleteView(DeleteView):
    model = production_order
    template_name = 'production_order/production_order_list.html'
    success_url = reverse_lazy('production_order_list')
   