from django.shortcuts import render, get_object_or_404
from .models import Product, Category, SubCategory


def catalog(request):
    products = Product.objects.filter(is_active=True)
    categories = Category.objects.all()
    return render(request, "catalog/catalog.html", {
        "products": products,
        "categories": categories,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    return render(request, "catalog/product_detail.html", {
        "product": product,
    })


def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, is_active=True)
    return render(request, "catalog/category.html", {
        "category": category,
        "products": products,
    })
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Product, CartItem, Cart
from django.urls import reverse

@login_required
def cart_view(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = cart.items.select_related('product')
    return render(request, 'cart/cart.html', {'cart': cart, 'items': items})

@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk, is_active=True)
    cart, _ = Cart.objects.get_or_create(user=request.user)

    # price snapshot: use final price if discount
    price = product.final_price() if hasattr(product, 'final_price') and callable(product.final_price) else product.price

    item, created = CartItem.objects.get_or_create(cart=cart, product=product, defaults={'price': price, 'quantity': 1})
    if not created:
        item.quantity += 1
        # keep price snapshot the same
        item.save()
    return redirect('cart')

@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    return redirect('cart')

@login_required
def update_cart_quantity(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
        qty = int(request.POST.get('quantity', 1))
        if qty <= 0:
            item.delete()
        else:
            item.quantity = qty
            item.save()
    return redirect('cart')

@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user)
    if request.method == 'POST':
        # Простая заглушка — в реальном проекте здесь создаётся Order, списывается оплата и т.д.
        # Для demo — очистим корзину и покажем success.
        cart.items.all().delete()
        return render(request, 'cart/checkout_success.html')
    return render(request, 'cart/checkout.html', {'cart': cart})
