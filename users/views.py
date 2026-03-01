from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .forms import UserRegisterForm, UserLoginForm
from .models import User
from catalog.models import Product
from catalog.forms import ProductForm, ProductImageFormSet, SpecFormSet

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('profile')
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = authenticate(request, email=email, password=password)
            if user:
                login(request, user)
                return redirect('profile')
    else:
        form = UserLoginForm()
    return render(request, 'users/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def profile_view(request):
    if request.user.is_seller:
        return redirect('seller_dashboard')
    return render(request, 'users/profile.html')

@login_required
def seller_dashboard(request):
    if not request.user.is_seller:
        return redirect('profile')

    products = Product.objects.filter(user=request.user)

    return render(request, 'seller_dashboard.html', {
        'products': products
    })
@login_required
def add_product(request):
    if not request.user.is_seller:
        return redirect('profile')

    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.user = request.user
            product.save()

            img_formset = ProductImageFormSet(request.POST, request.FILES, instance=product)
            spec_formset = SpecFormSet(request.POST, instance=product)
            if img_formset.is_valid() and spec_formset.is_valid():
                img_formset.save()
                spec_formset.save()
                return redirect('seller_dashboard')
    else:
        form = ProductForm()
        img_formset = ProductImageFormSet()
        spec_formset = SpecFormSet()

    return render(request, 'seller/product_form.html', {
        'form': form,
        'img_formset': img_formset,
        'spec_formset': spec_formset,
        'is_edit': False
    })

@login_required
def edit_product(request, pk):
    if not request.user.is_seller:
        return redirect('profile')

    product = get_object_or_404(Product, pk=pk, user=request.user)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        img_formset = ProductImageFormSet(request.POST, request.FILES, instance=product)
        spec_formset = SpecFormSet(request.POST, instance=product)

        if form.is_valid() and img_formset.is_valid() and spec_formset.is_valid():
            form.save()
            img_formset.save()
            spec_formset.save()
            return redirect('seller_dashboard')
    else:
        form = ProductForm(instance=product)
        img_formset = ProductImageFormSet(instance=product)
        spec_formset = SpecFormSet(instance=product)

    return render(request, 'seller/product_form.html', {
        'form': form,
        'img_formset': img_formset,
        'spec_formset': spec_formset,
        'is_edit': True,
        'product': product
    })

