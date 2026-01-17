from django.shortcuts import render, redirect, get_object_or_404
from .models import worker
from .forms import workerform

# Create your views here.

def worker_list(request):
    workers=worker.objects.all()
    return render(request, 'worker/worker_list.html', {'workers': workers})


def worker_create(request):
    if request.method == 'POST':
        form = workerform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('worker_list')
    else:
        form = workerform()
    return render(request, 'worker/worker_form.html', {'form': form})

def worker_update(request, pk):
   worker_instance = get_object_or_404(worker, pk=pk)
   if request.method == 'POST':
       form = workerform(request.POST, instance=worker_instance)
       if form.is_valid():
           form.save()
           return redirect('worker_list')
   else:
       form = workerform(instance=worker_instance)
   return render(request, 'worker/worker_form.html', {'form': form})


def worker_delete(request, pk):
    worker_instance = get_object_or_404(worker, pk=pk)
    worker_instance.delete()
    return redirect('worker_list')
   