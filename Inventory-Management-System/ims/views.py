from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required

from .models import Customer, Product, Supplier, Purchase, Order


# -------------------------------
# LOGIN PAGE
# -------------------------------

def login_view(request):

    if request.user.is_authenticated and request.user.is_staff:
        return redirect('dashboard')

    error = None

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(
    request,
    username=username,
    password=password
)

        if user is not None and user.is_active and user.is_staff:

            login(request, user)
            return redirect('dashboard')

        error = "Incorrect username/password or administrator access required."

    return render(
        request,
        'login.html',
        {'error': error}
    )


# -------------------------------
# LOGOUT
# -------------------------------

def logout_view(request):

    if request.method == 'POST':

        logout(request)

        return redirect('login')

    return redirect('dashboard')


# -------------------------------
# DASHBOARD
# -------------------------------

@staff_member_required(login_url='login')
def dashboard(request):

    return render(request, 'dashboard.html')


# -------------------------------
# CUSTOMERS
# -------------------------------

@staff_member_required(login_url='login')
def customer_list(request):

    customers = Customer.objects.all()

    return render(
        request,
        'customer_list.html',
        {'customers': customers}
    )


# -------------------------------
# PRODUCTS
# -------------------------------

@staff_member_required(login_url='login')
def product_list(request):

    products = Product.objects.all()

    return render(
        request,
        'product_list.html',
        {'products': products}
    )


# -------------------------------
# SUPPLIERS
# -------------------------------

@staff_member_required(login_url='login')
def supplier_list(request):

    suppliers = Supplier.objects.all()

    return render(
        request,
        'supplier_list.html',
        {'suppliers': suppliers}
    )


# -------------------------------
# PURCHASES
# -------------------------------

@staff_member_required(login_url='login')
def purchase_list(request):

    purchases = Purchase.objects.all()

    return render(
        request,
        'purchase_list.html',
        {'purchases': purchases}
    )


# -------------------------------
# ORDERS
# -------------------------------

@staff_member_required(login_url='login')
def order_list(request):

    orders = Order.objects.all()

    return render(
        request,
        'order_list.html',
        {'orders': orders}
    )