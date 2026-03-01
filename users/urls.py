from django.urls import path
from .views import register_view, login_view, logout_view, profile_view, seller_dashboard, add_product, edit_product, delete_product

urlpatterns = [
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
    path('seller_dashboard/', seller_dashboard, name='seller_dashboard'),

    # seller product CRUD
    path('seller/products/add/', add_product, name='add_product'),
    path('seller/products/<int:pk>/edit/', edit_product, name='edit_product'),
    path('seller/products/<int:pk>/delete/', delete_product, name='delete_product'),
]
