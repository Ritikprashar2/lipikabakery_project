from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Product, Category, CartItem, Order, OrderItem,BakeryProfile, NavItem, News
from .forms import RegisterForm
# from .forms import BakeryProfileForm
from django.db.models import Q

# 🏠 Homepage
def index(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()

    search_query = request.GET.get('q', '')
    sort_by = request.GET.get('sort', '')
    action = request.GET.get('action')

    # Search button clicked
    if action == 'search' and search_query:
        products = products.filter(
            Q(name__icontains=search_query) | Q(description__icontains=search_query)
        )

    # Filter button clicked
    if action == 'filter' and sort_by:
        if sort_by == 'price_low':
            products = products.order_by('price')
        elif sort_by == 'price_high':
            products = products.order_by('-price')
        elif sort_by == 'sold':
            products = products.order_by('-sold')  # Ensure you have this field

    context = {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'sort_by': sort_by,
    }

    return render(request, 'index.html', context)


# 🧍 Register
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            profile_picture = form.cleaned_data.get('profile_picture')

            # Create associated BakeryProfile
            BakeryProfile.objects.create(
                user=user,
                profile_picture=profile_picture
            )

            login(request, user)
            return redirect('index')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


# 🔐 Login
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, "Invalid credentials.")
    return render(request, 'login.html')


# 🚪 Logout
def logout_view(request):
    logout(request)
    return redirect('index')


# 🛒 Cart
@login_required
def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    messages.success(request, "Item added to cart!")
    return redirect('index')

@login_required
def cart_view(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})

    context = {'items': items, 'total': total}
    return render(request, 'cart.html', context)


@login_required
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
        messages.success(request, "Item removed from cart!")
    return redirect('cart')


# -----------------------------
# CONTACT PAGE
# -----------------------------
def contact_view(request):
    bakery = BakeryProfile.objects.first()  # optional model with bakery info
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Here, you could save messages in DB or send email
        print(f"Contact from {name} ({email}): {message}")
        messages.success(request, "Thank you! Your message has been sent.")
        return redirect('contact')

    return render(request, 'contact.html', {'bakery': bakery})


# -----------------------------
# PROFILE PAGE
# -----------------------------
@login_required
def profile_view(request):
    user = request.user
    orders = Order.objects.filter(user=user).order_by('-id')  # most recent first
    return render(request, 'profile.html', {'user': user, 'orders': orders})

@login_required
def edit_profile_view(request):
    # Get or create profile
    profile, created = BakeryProfile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # Update User fields
        request.user.first_name = request.POST.get('first_name')
        request.user.last_name = request.POST.get('last_name')
        request.user.email = request.POST.get('email')
        request.user.save()

        # Update profile picture
        if 'profile_picture' in request.FILES:
            profile.profile_picture = request.FILES['profile_picture']
            profile.save()

        return redirect('profile')  # Redirect to profile page after saving

    return render(request, 'edit_profile.html', {'profile': profile})

# CHECKOUT PAGE
# -----------------------------
@login_required
def checkout_view(request):
    cart = request.session.get('cart', {})
    if not cart:
        messages.warning(request, "Your cart is empty.")
        return redirect('cart')

    items = []
    cart_total = 0
    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        subtotal = product.price * quantity
        cart_total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})

    if request.method == 'POST':
        address = request.POST.get('address')
        payment_method = request.POST.get('payment_method')

        # Create order
        order = Order.objects.create(
            user=request.user,
            total_amount=cart_total,
            address=address,
            payment_method=payment_method,
            status='Pending'
        )

        # Add order items
        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['quantity'],
                price=item['product'].price
            )

        # Clear cart
        request.session['cart'] = {}

        messages.success(request, "Order placed successfully!")
        return redirect('profile')

    context = {'cart_items': items, 'cart_total': cart_total}
    return render(request, 'checkout.html', context)




# @login_required
# def checkout_view(request):
#     cart = request.session.get('cart', {})
#     if not cart:
#         messages.warning(request, "Your cart is empty.")
#         return redirect('cart')

#     items = []
#     cart_total = 0
#     for product_id, quantity in cart.items():
#         product = get_object_or_404(Product, id=product_id)
#         subtotal = product.price * quantity
#         cart_total += subtotal
#         items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})

#     if request.method == 'POST':
#         address = request.POST.get('address')
#         payment_method = request.POST.get('payment_method')

#         # Create order
#         order = Order.objects.create(
#             user=request.user,
#             total_amount=cart_total,
#             address=address,
#             payment_method=payment_method,
#             status='Pending'
#         )

#         # Add order items
#         for item in items:
#             order.items.create(
#                 product=item['product'],
#                 quantity=item['quantity'],
#                 price=item['product'].price
#             )

#         # Clear cart
#         request.session['cart'] = {}

#         messages.success(request, "Order placed successfully!")
#         return redirect('profile')

#     context = {'cart_items': items, 'cart_total': cart_total}
#     return render(request, 'checkout.html', context)



@login_required
def order_success_view(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    return render(request, 'order_success.html', {'order': order})








# from django.shortcuts import render, get_object_or_404, redirect
# from .models import Product, Order, OrderItem
# from .forms import RegistrationForm, CheckoutForm
# from django.contrib.auth import login
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from django.views.decorators.http import require_POST

# # Simple cart in session
# CART_SESSION_ID = 'cart'

# def _get_cart(request):
#     return request.session.get(CART_SESSION_ID, {})

# def _save_cart(request, cart):
#     request.session[CART_SESSION_ID] = cart
#     request.session.modified = True

# def index(request):
#     qs = Product.objects.filter(available=True)
#     category = request.GET.get('category')
#     if category:
#         qs = qs.filter(category=category)
#     return render(request, 'index.html', {'products': qs})

# def product_detail(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     return render(request, 'product.html', {'product': product})

# @require_POST
# def add_to_cart(request, pk):
#     product = get_object_or_404(Product, pk=pk)
#     cart = _get_cart(request)
#     strpk = str(pk)
#     cart[strpk] = cart.get(strpk, 0) + 1
#     _save_cart(request, cart)
#     messages.success(request, f'Added {product.name} to cart')
#     return redirect('cart')

# @require_POST
# def remove_from_cart(request, pk):
#     cart = _get_cart(request)
#     strpk = str(pk)
#     if strpk in cart:
#         del cart[strpk]
#         _save_cart(request, cart)
#     return redirect('cart')

# def cart_view(request):
#     cart = _get_cart(request)
#     items = []
#     total = 0
#     for pk, qty in cart.items():
#         product = get_object_or_404(Product, pk=int(pk))
#         subtotal = product.price * qty
#         items.append({'product': product, 'qty': qty, 'subtotal': subtotal})
#         total += subtotal
#     return render(request, 'cart.html', {'items': items, 'total': total})

# # @login_required
# def checkout(request):
#     cart = _get_cart(request)
#     if not cart:
#         messages.info(request, 'Your cart is empty')
#         return redirect('index')

#     if request.method == 'POST':
#         form = CheckoutForm(request.POST)
#         if form.is_valid():
#             order = form.save(commit=False)
#             order.user = request.user
#             order.save()
#             for pk, qty in cart.items():
#                 product = get_object_or_404(Product, pk=int(pk))
#                 OrderItem.objects.create(order=order, product=product, quantity=qty)
#             request.session[CART_SESSION_ID] = {}
#             messages.success(request, 'Order placed successfully!')
#             return redirect('profile')
#     else:
#         form = CheckoutForm()
#     return render(request, 'checkout.html', {'form': form})

# def register(request):
#     if request.method == 'POST':
#         form = RegistrationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             messages.success(request, 'Registration successful')
#             return redirect('index')
#     else:
#         form = RegistrationForm()
#     return render(request, 'register.html', {'form': form})

# # @login_required
# def profile(request):
#     if request.user.is_authenticated:
#         orders = request.user.orders.all()
#     else:
#         orders = [] 
#     return render(request, 'profile.html', {'orders': orders})


# def contact(request):
#     return render(request,"contact.html")
