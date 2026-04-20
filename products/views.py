from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Product
from .cart import Cart

def product_list(request):
    products = Product.objects.filter(available=True)
    paginator = Paginator(products, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'products/product_list.html', {
        'page_obj': page_obj
    })

def add_to_cart(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product)
    return redirect('product_list')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'products/cart_detail.html', {'cart': cart})

def remove_from_cart(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('cart_detail')

from .models import Comment

def add_comment(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            Comment.objects.create(product=product, text=text)

    return redirect('product_list')
from django.contrib.auth.decorators import login_required

@login_required
def add_comment(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.method == "POST":
        text = request.POST.get("text")
        if text:
            Comment.objects.create(
                product=product,
                user=request.user,
                text=text
            )

    return redirect('product_list')
def product_list(request):
    products = Product.objects.filter(available=True)

    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)

    paginator = Paginator(products, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'products/product_list.html', {
        'page_obj': page_obj,
        'query': query
    })
@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if comment.user == request.user:
        comment.delete()

    return redirect('product_list')
@login_required
def checkout(request):
    cart = Cart(request)

    Order.objects.create(
        user=request.user,
        total_price=cart.get_total_price()
    )

    cart.clear()

    return redirect('product_list')