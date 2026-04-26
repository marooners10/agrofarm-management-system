from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Product, Order
from .forms import ProductForm, OrderForm
from django.contrib.auth.models import User
from django.contrib import messages 
import json
from django.http import JsonResponse

# Create your views here.
def home(request):
    return render(request, 'partials/home.html')


@login_required(login_url='user-login')
def index(request):
    # 1. FETCHING DATA
    # Admin sees all orders; Staff see only their own.
    if request.user.is_superuser:
        orders = Order.objects.all().order_by('-date')
    else:
        orders = Order.objects.filter(staff=request.user).order_by('-date')

    products = Product.objects.all()

    # 2. UNIVERSAL ORDER & DEDUCTION LOGIC
    # This runs for BOTH Admin and Staff.
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.staff = request.user 
            
            # Fetch the specific product linked to the order
            product = instance.product
            
            # Check if requested quantity exists in stock
            if product.quantity >= instance.order_quantity:
                # DEDUCTION: This updates the global Product inventory
                product.quantity -= instance.order_quantity
                product.save() # Saves new quantity to Database
                
                # SAVE ORDER: Creates the order record
                instance.save()
                
                # SUCCESS MESSAGE
                messages.success(request, f'Order for {product.name} placed successfully.')
                
                # IMPORTANT: Use the exact URL name defined in your urls.py
                return redirect('dashboard-index')
            else:
                # FAIL MESSAGE: Stock too low
                messages.error(request, f'Insufficient stock! Only {product.quantity} left.')
                return redirect('dashboard-index')
    else:
        form = OrderForm()

    # 3. PREPARE CONTEXT & CHART DATA
    context = {
        'orders': orders,
        'form': form,
        'order_labels': json.dumps([o.product.name for o in orders]),
        'order_data': json.dumps([o.order_quantity for o in orders]),
        'product_labels': json.dumps([p.name for p in products]),
        'product_data': json.dumps([p.quantity for p in products]),
        'orders_count': Order.objects.count(), # Global count for Admin stats
        'workers_count': User.objects.count(),
        'products_count': products.count(),
    }

    return render(request, 'dashboard/index.html', context)



@login_required(login_url='user-login')
def staff(request):#for staff
    workers = User.objects.all()
    workers_count = workers.count()# Counts the total users
    orders_count = Order.objects.all().count()
    products_count = Product.objects.all().count()
    context={
        'workers': workers,
        'workers_count': workers_count,
        'orders_count': orders_count,
        'products_count': products_count
    }
    return render(request, 'dashboard/staff.html', context) #parameter and name of template


@login_required(login_url='user-login')
def staff_detail(request, pk): #for staff's detail
    workers = User.objects.get(id=pk)
    context ={
        'workers': workers
    } 
    return render(request, 'dashboard/staff_detail.html', context)


@login_required(login_url='user-login')
def product(request):
    items = Product.objects.all()#using Object Relational Mapping
    products_count = Product.objects.count() # of total product
    workers_count = User.objects.all().count()
    orders_count = Order.objects.all().count()

    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            product_name = form.cleaned_data.get('name')#grabbing the name from models
            messages.success(request, f'{product_name} has been added.')
            return redirect('dashboard-product')
        else:
            print("Form errors:", form.errors)
    else:
        form = ProductForm()
    context={
        'items': items,
        'form': form,
        'products_count' : products_count,
        'workers_count': workers_count,
        'orders_count': orders_count
    }
    return render(request, 'dashboard/product.html', context) #parameter and name of template



@login_required(login_url='user-login')
def product_delete(request, pk): #for deleting product
    item = Product.objects.get(id=pk) #delete specific product
    if request.method == 'POST':
        item.delete()
        return redirect('dashboard-product')
    return render(request, 'dashboard/product_delete.html')


@login_required(login_url='user-login')
def product_update(request, pk): #for editing particular product
    item = Product.objects.get(id=pk)
    if request.method=='POST':
        form = ProductForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('dashboard-product')
    else:
        form = ProductForm(instance=item)
    context={
        'form': form
    }
    return render (request, 'dashboard/product_update.html', context)


@login_required(login_url='user-login')
def order(request):
    # Fetching: Admin sees all, Staff sees only their own
    if request.user.is_superuser:
        orders = Order.objects.all().order_by('-date')
    else:
        # This ensures the list only contains records for the logged-in user
        orders = Order.objects.filter(staff=request.user).order_by('-date')

    # Submission Logic:
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            instance = form.save(commit=False)
            instance.staff = request.user 
            
            # --- STOCK DEDUCTION LOGIC ---
            product = instance.product 
            if product.quantity >= instance.order_quantity:
                # Deduct the ordered amount from product stock
                product.quantity -= instance.order_quantity
                product.save()  # Save the updated Product quantity
                
                instance.save() # Save the Order record
                messages.success(request, f'Order for {product.name} placed successfully.')
                return redirect('dashboard-order')
            else:
                # Handle cases where order quantity > available stock
                messages.error(request, f'Insufficient stock for {product.name}!')
    else:
        form = OrderForm()

    context = {
        'orders': orders,
        'form': form,
        'orders_count': orders.count(),
        'workers_count': User.objects.count(),
        'products_count': Product.objects.count(),
    }
    return render(request, 'dashboard/order.html', context)



@login_required(login_url='user-login')
def realtime_data(request):
    orders = Order.objects.all()
    products = Product.objects.all()
    users = User.objects.all()

    data = {
        "orders_count": orders.count(),
        "products_count": products.count(),
        "workers_count": users.count(),
        "order_labels": [order.product.name for order in orders],
        "order_data": [order.order_quantity for order in orders],
        "product_labels": [product.name for product in products],
        "product_data": [product.quantity for product in products],
    }

    return JsonResponse(data)