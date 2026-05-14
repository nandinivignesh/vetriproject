from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
     path(
        'laptops/',
        views.laptop_products,
        name='laptop_products'
    ),

    path('women/', views.women_products, name='women_products'),
path('men/', views.men_products, name='men_products'),
path('children/', views.children_products, name='children_products'),

 path(
        'add-to-cart/<int:product_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    path(
        'cart/',
        views.cart,
        name='cart'
    ),

    path(
    'increase/<int:cart_id>/',
    views.increase_quantity,
    name='increase_quantity'
),

path(
    'decrease/<int:cart_id>/',
    views.decrease_quantity,
    name='decrease_quantity'
),

 path(
        'wishlist/',
        views.wishlist,
        name='wishlist'
    ),


path(
    'add-old-wishlist/<int:product_id>/',
    views.add_old_wishlist,
    name='add_old_wishlist'
),

path(
    'add-fashion-wishlist/<int:product_id>/',
    views.add_fashion_wishlist,
    name='add_fashion_wishlist'
),
path('shirts/', views.shirt_page, name='shirt_page'),

    path('shorts/', views.shorts_page, name='shorts_page'),

    path('shoes/', views.shoes_page, name='shoes_page'),

    path('wallet/', views.wallet_page, name='wallet_page'),

    path(
    'all-products/',
    views.all_products,
    name='all_products'
),

path(
    'shirt-page/',
    views.shirt_page,
    name='shirt_page'
),

path(
    'women-page/',
    views.women_page,
    name='women_page'
),

path(
    'children-page/',
    views.children_page,
    name='children_page'
),

path(
    'fashion-detail/<int:id>/',
    views.fashion_detail,
    name='fashion_detail'
),

path(
    'search/',
    views.search_page,
    name='search_page'
),
path(
    'women-products/',
    views.women_page,
    name='women_page'
),

path(
    'perfume/',
    views.perfume_page,
    name='perfume_page'
),
path(
    'jewellery/',
    views.jewellery_page,
    name='jewellery_page'
),

path('checkout/', views.checkout, name='checkout'),

path('cod-success/', views.cod_success, name='cod_success'),

path('payment-failed/', views.payment_failed, name='payment_failed'),
]