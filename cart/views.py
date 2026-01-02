from django.shortcuts import render,redirect, get_object_or_404
from products.models import Product

# Create your views here.

def add_to_cart(request, product_id):
    cart = request.session.get_or_create('cart', {})
    product = get_object_or_404(Product, id=product_id)

    product_id = str(product_id)

    if product_id in cart:
        cart[product_id]['quantity'] += 1
    else:
        cart[product_id] = {
            'name': product.name,
            'price': product.price,
            'quantity': 1,
            'image': product.image.url
            }
    request.session['cart'] = cart
    request.session.modified = True
    return redirect('view_cart')


def view_cart(request):
    cart = request.session.get('cart', {})
    total_price = sum(
        item['price']*item['quantity']
        for item in cart.values()
        )
    return render(request,'cart/cart.html',
                  {'cart':cart,'total_price':total_price}
                  )


def remove_from_cart(request):
    cart = request.session.get('cart',{})
    product_id = str(product_id)

    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart
        request.session.modified = True

    return redirect('view_cart')