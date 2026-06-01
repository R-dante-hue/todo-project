from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category


def products_view(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'webapp/products.html', {'products': products})


def product_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'webapp/product_detail.html', {'product': product})


def category_add_view(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        if title:
            Category.objects.create(title=title, description=description)
            return redirect('categories')
    return render(request, 'webapp/category_add.html')


def product_add_view(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        price = request.POST.get('price', '').strip()
        image_url = request.POST.get('image_url', '').strip()
        category_id = request.POST.get('category_id')
        
        if title and price and image_url and category_id:
            category = get_object_or_404(Category, pk=category_id)
            product = Product.objects.create(
                title=title,
                description=description,
                price=price,
                image_url=image_url,
                category=category
            )
            return redirect('product_detail', pk=product.pk)
    
    categories = Category.objects.all()
    return render(request, 'webapp/product_add.html', {'categories': categories})


def categories_view(request):
    categories = Category.objects.all()
    return render(request, 'webapp/categories.html', {'categories': categories})


def category_edit_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.title = request.POST.get('title', '').strip()
        category.description = request.POST.get('description', '').strip()
        category.save()
        return redirect('categories')
    return render(request, 'webapp/category_edit.html', {'category': category})


def category_delete_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
    return redirect('categories')


def product_edit_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.title = request.POST.get('title', '').strip()
        product.description = request.POST.get('description', '').strip()
        product.price = request.POST.get('price', '').strip()
        product.image_url = request.POST.get('image_url', '').strip()
        category_id = request.POST.get('category_id')
        if category_id:
            product.category = get_object_or_404(Category, pk=category_id)
        product.save()
        return redirect('product_detail', pk=product.pk)
    
    categories = Category.objects.all()
    return render(request, 'webapp/product_edit.html', {
        'product': product,
        'categories': categories
    })


def product_delete_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
    return redirect('products')