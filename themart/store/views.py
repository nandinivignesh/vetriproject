from django.shortcuts import render

from .models import Product

from django.shortcuts import get_object_or_404, redirect
from .models import Product, Cart, Wishlist

from .models import FashionProduct
from django.shortcuts import render, get_object_or_404

from .models import FashionWishlist

from django.conf import settings


def home(request):

    products = Product.objects.all()

    cart_count = Cart.objects.count()

    wishlist_count = Wishlist.objects.count()

    return render(
        request,
        'store/home.html',
        {
            'products': products,
            'cart_count': cart_count,
            'wishlist_count': wishlist_count
        }
    )

def laptop_products(request):
    return render(request, 'store/laptop.html')

def women_products(request):
    return render(request, 'store/women.html')


def men_products(request):
    return render(request, 'store/men.html')


def children_products(request):
    return render(request, 'store/children.html')

def add_to_cart(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    cart_item, created = Cart.objects.get_or_create(
        product=product
    )

    if not created:

        cart_item.quantity += 1

        cart_item.save()

    return redirect('cart')

def cart(request):

    cart_items = Cart.objects.all()

    total = 0

    for item in cart_items:

        total += item.total_price()

    return render(
        request,
        'store/cart.html',
        {
            'cart_items': cart_items,
            'total': total
        }
    )

def increase_quantity(request, cart_id):

    cart_item = get_object_or_404(
        Cart,
        id=cart_id
    )

    cart_item.quantity += 1

    cart_item.save()

    return redirect('cart')



def decrease_quantity(request, cart_id):

    cart_item = get_object_or_404(
        Cart,
        id=cart_id
    )

    if cart_item.quantity > 1:

        cart_item.quantity -= 1

        cart_item.save()

    else:

        cart_item.delete()

    return redirect('cart')

# def add_to_wishlist(request, product_id):

#     product = get_object_or_404(
#         Product,
#         id=product_id
#     )

#     Wishlist.objects.get_or_create(
#         product=product
#     )

#     return redirect('wishlist')

# def add_to_wishlist(request, product_id):

#     product = get_object_or_404(
#         FashionProduct,
#         id=product_id
#     )

#     Wishlist.objects.get_or_create(
#         product=product
#     )

#     return redirect('wishlist')

# def add_to_wishlist(request, product_id):

#     product = get_object_or_404(
#         FashionProduct,
#         id=product_id
#     )

#     FashionWishlist.objects.get_or_create(
#         product=product
#     )

#     return redirect('wishlist')

# def wishlist(request):

#     wishlist_items = FashionWishlist.objects.all()

#     return render(
#         request,
#         'store/wishlist.html',
#         {
#             'wishlist_items': wishlist_items
#         }
#     )

# def wishlist(request):

#     wishlist_items = Wishlist.objects.all()

#     return render(
#         request,
#         'store/wishlist.html',
#         {
#             'wishlist_items': wishlist_items
#         }
#     )
def add_old_wishlist(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id
    )

    Wishlist.objects.get_or_create(
        product=product
    )

    return redirect('wishlist')

def add_fashion_wishlist(request, product_id):

    product = get_object_or_404(
        FashionProduct,
        id=product_id
    )

    FashionWishlist.objects.get_or_create(
        product=product
    )

    return redirect('wishlist')
def wishlist(request):

    wishlist_items = Wishlist.objects.all()

    return render(
        request,
        'store/wishlist.html',
        {
            'wishlist_items': wishlist_items
        }
    )

def wishlist(request):

    wishlist_items = FashionWishlist.objects.all()

    return render(
        request,
        'store/wishlist.html',
        {
            'wishlist_items': wishlist_items
        }
    )

def shirt_page(request):
    return render(request, 'store/shirt.html')


def shorts_page(request):
    return render(request, 'store/shorts.html')


def shoes_page(request):
    return render(request, 'store/shoes.html')


def wallet_page(request):
    return render(request, 'store/wallet.html')

def all_products(request):

    products = FashionProduct.objects.all()

    return render(
        request,
        'store/all_products.html',
        {'products': products}
    )




# MEN PRODUCTS

def shirt_page(request):

    products = FashionProduct.objects.filter(
        category='men'
    )

    return render(
        request,
        'store/shirt.html',
        {'products': products}
    )




# WOMEN PRODUCTS

def women_page(request):

    products = FashionProduct.objects.filter(
        category='women'
    )

    return render(
        request,
        'store/women_products.html',
        {'products': products}
    )




# CHILDREN PRODUCTS

def children_page(request):

    products = FashionProduct.objects.filter(
        category='children'
    )

    return render(
        request,
        'store/children_products.html',
        {'products': products}
    )





# DETAIL PAGE

def fashion_detail(request, id):

    product = get_object_or_404(
        FashionProduct,
        id=id
    )

    return render(
        request,
        'store/fashion_detail.html',
        {'product': product}
    )

def search_page(request):

    query = request.GET.get('q')



    # MEN

    if query.lower() == 'men':

        return redirect('shirt_page')



    # WOMEN

    elif query.lower() == 'women':

        return redirect('women_page')



    # CHILDREN

    elif query.lower() == 'children':

        return redirect('children_page')



    # ALL PRODUCTS

    elif query.lower() == 'all':

        return redirect('all_products')



    # DEFAULT

    return redirect('home')

def perfume_page(request):
    return render(
        request,
        'store/perfume.html'
    )

def jewellery_page(request):

    return render(
        request,
        'store/jewellery.html'
    )

# from django.contrib import messages


# def checkout(request):

#     cart_items = Cart.objects.all()

#     total = 0

#     for item in cart_items:
#         total += item.total_price()

#     if request.method == "POST":

#         payment_method = request.POST.get('payment_method')

#         gift_code = request.POST.get('gift_code')

#         final_total = total

#         # GIFT CODE

#         if gift_code == "MART100":
#             final_total = total - 100

#         # CASH ON DELIVERY

#         if payment_method == "cod":

#             Cart.objects.all().delete()

#             return redirect('cod_success')

#         # RAZORPAY

#         elif payment_method == "razorpay":

#             return render(
#                 request,
#                 'store/razorpay_payment.html',
#                 {
#                     'final_total': final_total
#                 }
#             )
#         return render(
#     request,
#     'store/razorpay_payment.html',
#     {
#         'final_total': final_total,
#         'razorpay_key': settings.RAZORPAY_KEY_ID
#     }
# )

from django.conf import settings
from django.shortcuts import render, redirect
from .models import Cart


def checkout(request):

    cart_items = Cart.objects.all()

    total = 0

    for item in cart_items:

        total += item.total_price()



    if request.method == "POST":

        payment_method = request.POST.get(
            'payment_method'
        )

        gift_code = request.POST.get(
            'gift_code'
        )

        final_total = total



        # GIFT CODE

        if gift_code == "MART100":

            final_total = total - 100



        # COD

        if payment_method == "cod":

            Cart.objects.all().delete()

            return redirect(
                'cod_success'
            )



        # RAZORPAY

        elif payment_method == "razorpay":

            return render(
                request,
                'store/razorpay_payment.html',
                {
                    'final_total': final_total,
                    'razorpay_key':
                    settings.RAZORPAY_KEY_ID
                }
            )



    # VERY IMPORTANT

    return render(
        request,
        'store/checkout.html',
        {
            'cart_items': cart_items,
            'total': total
        }
    )


def cod_success(request):

    return render(
        request,
        'store/cod_success.html'
    )


def payment_failed(request):

    return render(
        request,
        'store/payment_failed.html'
    )

