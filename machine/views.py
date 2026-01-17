from django.shortcuts import render
from django.views.generic import ListView,CreateView,UpdateView,DeleteView
from .models import machine
from django.urls import reverse_lazy
from .forms import machineform

class MachineListView(ListView):
    model=machine
    template_name='machine/machine_list.html'
    context_object_name='machines'
    
class MachineCreateView(CreateView):
    model=machine
    form_class=machineform
    template_name='machine/machine_form.html'
    success_url=reverse_lazy('machine_list')
    
class MachineUpdateView(UpdateView):
    model=machine
    form_class=machineform
    template_name='machine/machine_form.html'
    success_url=reverse_lazy('machine_list')
    
    
class MachineDeleteView(DeleteView):
    model=machine
    template_name='machine/machine_list.html'
    success_url=reverse_lazy('machine_list')

# Create your views here.
