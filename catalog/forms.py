from django import forms
from .models import Product, ProductImage, Specification

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['title','article','description','price','discount_percent','category','subcategory','is_active']

class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        fields = ['image']

# Для простоты — будем добавлять много изображений через несколько полей (локально)
ProductImageFormSet = forms.inlineformset_factory(Product, ProductImage, form=ProductImageForm, extra=3, can_delete=True)
SpecFormSet = forms.inlineformset_factory(Product, Specification, fields=('key','value'), extra=3, can_delete=True)
