from django.shortcuts import redirect, render
from .models import *
from .forms import *

# Create your views here.
def index(request):
    return render(request, 'index.html')

def add_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_customers')
    else:
        form = CustomerForm()
    return render(request, 'add_customer.html', {'form': form})

def view_customers(request):
    customers = Customer.objects.all()
    query = request.GET.get('search', '')
    
    if query:
        customers = customers.filter(Name__icontains=query)
    
    return render(request, 'view_customers.html', {'customers': customers, 'query': query})