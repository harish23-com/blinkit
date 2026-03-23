from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Order


# ── HOME PAGE ──────────────────────────────
def home(request):
    products = Product.objects.filter(stock__gt=0)  # only in-stock products
    return render(request, 'shop/home.html', {'products': products})


# ── SIGNUP ─────────────────────────────────
def signup(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken!')
        else:
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            messages.success(request, f'Welcome, {username}!')
            return redirect('home')
    return render(request, 'shop/signup.html')


# ── LOGIN ──────────────────────────────────
def login_view(request):
    if request.method == 'POST':
        user = authenticate(username=request.POST['username'],
                            password=request.POST['password'])
        if user:
            login(request, user)
            return redirect('home')
        messages.error(request, 'Wrong username or password!')
    return render(request, 'shop/login.html')


# ── LOGOUT ─────────────────────────────────
def logout_view(request):
    logout(request)
    return redirect('home')


# ── ADD TO CART (stored in session) ────────
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})          # load cart from session
    key  = str(product_id)
    cart[key] = cart.get(key, 0) + 1               # increase qty by 1
    request.session['cart'] = cart                  # save back to session
    messages.success(request, 'Added to cart!')
    return redirect('home')


# ── REMOVE FROM CART ───────────────────────
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart.pop(str(product_id), None)                 # remove item
    request.session['cart'] = cart
    return redirect('cart')


# ── VIEW CART ──────────────────────────────
def cart(request):
    cart_session = request.session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart_session.items():
        product = get_object_or_404(Product, id=int(pid))
        subtotal = product.price * qty
        total += subtotal
        items.append({'product': product, 'quantity': qty, 'subtotal': subtotal})
    return render(request, 'shop/cart.html', {'items': items, 'total': total})


# ── PLACE ORDER ────────────────────────────
@login_required
def place_order(request):
    cart_session = request.session.get('cart', {})
    if not cart_session:
        messages.error(request, 'Your cart is empty!')
        return redirect('cart')

    for pid, qty in cart_session.items():
        product = get_object_or_404(Product, id=int(pid))
        Order.objects.create(user=request.user, product=product, quantity=qty)

    request.session['cart'] = {}                    # clear cart
    messages.success(request, 'Order placed successfully! 🎉')
    return redirect('my_orders')


# ── MY ORDERS ──────────────────────────────
@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-ordered_at')
    return render(request, 'shop/orders.html', {'orders': orders})
