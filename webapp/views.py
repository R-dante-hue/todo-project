from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from .models import Task, Category, Product
from .forms import TaskForm
from django.utils.dateparse import parse_date



def task_list_view(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'webapp/task_list.html', {'tasks': tasks})


def task_detail_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, 'webapp/task_detail.html', {'task': task})


def task_create_view(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            Task.objects.create(
                description=form.cleaned_data['description'],
                detailed_description=form.cleaned_data.get('detailed_description', ''),
                status=form.cleaned_data['status'],
                due_date=form.cleaned_data.get('due_date')
            )
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'webapp/task_create.html', {'form': form})


def task_edit_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task.description = form.cleaned_data['description']
            task.detailed_description = form.cleaned_data.get('detailed_description', '')
            task.status = form.cleaned_data['status']
            task.due_date = form.cleaned_data.get('due_date')
            task.save()
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm(initial={
            'description': task.description,
            'detailed_description': task.detailed_description,
            'status': task.status,
            'due_date': task.due_date.strftime('%Y-%m-%d') if task.due_date else ''
        })
    return render(request, 'webapp/task_edit.html', {'form': form, 'task': task})


@require_http_methods(["GET", "POST"])
def task_delete_view(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'webapp/task_delete_confirm.html', {'task': task})


@require_http_methods(["POST"])
def task_mass_delete_view(request):
    task_ids = request.POST.getlist('task_ids')
    if task_ids:
        Task.objects.filter(pk__in=task_ids).delete()
    return redirect('task_list')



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
                title=title, description=description, price=price,
                image_url=image_url, category=category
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
    return render(request, 'webapp/product_edit.html', {'product': product, 'categories': categories})


def product_delete_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
    return redirect('products')