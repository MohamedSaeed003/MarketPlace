from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from product.models import Product

def product_list(request, id):
    products_list = [
        {
            'id': 1,
            'name': 'Product 1',
            'description': 'Description for Product 1',
            'price': 100.00
        },
        {
            'id': 2,
            'name': 'Product 2',
            'description': 'Description for Product 2',
            'price': 150.00
        },
        {
            'id': 3,
            'name': 'Product 3',
            'description': 'Description for Product 3',
            'price': 200.00
        }
    ]
    for item in products_list:
        id = int(id)
        if item['id'] == id:
            product = item
            return HttpResponse(f"Product details: {product}")
    else:
        return HttpResponse("Product not found")

def landing_page(request):
    return render(request, 'landing.html')
def all_product(request):
    products = Product.objects.all()
    return render(request, 'product/index.html', {'products': products})

def show_product(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product/product.html', {'product': product})

def create_product(request):
    from product.forms import ProductForm
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect(all_product)
    else:
        form = ProductForm()
    return render(request, 'product/create.html', {'form': form})

def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect(all_product)

def update_product(request, id):
    from product.forms import ProductForm
    product = get_object_or_404(Product, id=id)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('show_product', id=product.id)
    else:
        form = ProductForm(instance=product)
    return render(request, 'product/update.html', {'form': form, 'product': product})
