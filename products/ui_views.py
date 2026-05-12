from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import Product
from .forms import ProductForm


def product_list_ui(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})


def product_add_ui(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Product "{product.name}" was added successfully.')
            return redirect('product-list-ui')
    else:
        form = ProductForm()
    return render(request, 'products/product_form.html', {'form': form, 'action': 'Add'})


def product_edit_ui(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Product "{product.name}" was updated successfully.')
            return redirect('product-list-ui')
    else:
        form = ProductForm(instance=product)
    return render(request, 'products/product_form.html', {'form': form, 'action': 'Edit', 'product': product})


@require_http_methods(["POST"])
def product_delete_ui(request, pk):
    product = get_object_or_404(Product, pk=pk)
    name = product.name
    product.delete()
    messages.success(request, f'Product "{name}" was deleted.')
    return redirect('product-list-ui')
