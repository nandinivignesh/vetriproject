from django.db import models


class Product(models.Model):

    name = models.CharField(max_length=200)

    brand = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to='products/'
    )

    reviews = models.CharField(
        max_length=100,
        default='(4.1k) Customer Reviews'
    )

    status = models.CharField(
        max_length=100,
        default='Almost Sold Out'
    )

    def __str__(self):
        return self.name


class Cart(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField(default=1)

    def total_price(self):

        return self.product.price * self.quantity
    
class Wishlist(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    def __str__(self):

        return self.product.name
    
class Wishlist(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    def __str__(self):

        return self.product.name
    
from django.db import models


class FashionProduct(models.Model):

    CATEGORY_CHOICES = (
        ('men', 'Men'),
        ('women', 'Women'),
        ('children', 'Children'),
    )

    name = models.CharField(max_length=200)

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    image = models.ImageField(upload_to='fashion_products/')

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    description = models.TextField()

    color = models.CharField(max_length=100)

    size = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class FashionWishlist(models.Model):

    product = models.ForeignKey(
        FashionProduct,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product.name