from django.db import models
from django.contrib.auth.models import User



class NavItem(models.Model):
    title = models.CharField(max_length=100)
    url = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title
    
class BakeryProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=50, blank=True)
    state = models.CharField(max_length=50, blank=True)
    pincode = models.CharField(max_length=10, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return self.user.username


# Category Model
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name


# Product Model
class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, default='default-slug')
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2,default=0)
    stock = models.PositiveIntegerField(default=0)
    sold = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/',null=True, blank=True)
    available = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.5)

    def __str__(self):
        return self.name


# Order and OrderItem
class Order(models.Model):
    PAYMENT_CHOICES = [
        ('cod', 'Cash on Delivery'),
        ('card', 'Card Payment'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Processing', 'Processing'),
        ('Delivered', 'Delivered'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100 ,default='NA')
    email = models.EmailField(default='default@example.com')
    phone = models.CharField(max_length=15, default='0000000000')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2,default=0)
    address = models.TextField()
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES,default='COD')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.user.username}"

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.FloatField()

    @property
    def total_price(self):
        return self.quantity * self.price

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, default='0000000000')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.email})"


class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    @property
    def total_price(self):
        return self.quantity * self.product.price

    def __str__(self):
        return f"{self.user.username} - {self.product.name} ({self.quantity})"

class News(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)






# from django.db import models
# from django.contrib.auth.models import User
# from django.utils import timezone

# class Product(models.Model):
#     CATEGORY_CHOICES = [
#         ('cake','Cake'),('pizza','Pizza'),('pastry','Pastry'),('other','Other')
#     ]
#     name = models.CharField(max_length=120)
#     description = models.TextField(blank=True)
#     price = models.DecimalField(max_digits=8, decimal_places=2)
#     image = models.ImageField(upload_to='product_images/', blank=True, null=True)
#     category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other')
#     available = models.BooleanField(default=True)

#     def __str__(self):
#         return self.name

# class Order(models.Model):
#     STATUS_CHOICES = [
#         ('pending','Pending'), ('preparing','Preparing'), ('out_for_delivery','Out for delivery'), ('delivered','Delivered')
#     ]
#     user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
#     created_at = models.DateTimeField(default=timezone.now)
#     address = models.CharField(max_length=255)
#     scheduled_for = models.DateTimeField(null=True, blank=True)
#     paid = models.BooleanField(default=False)
#     status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending')

#     def total(self):
#         return sum(item.subtotal() for item in self.items.all())

#     def __str__(self):
#         return f'Order #{self.id} by {self.user.username}'

# class OrderItem(models.Model):
#     order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
#     product = models.ForeignKey(Product, on_delete=models.PROTECT)
#     quantity = models.PositiveIntegerField(default=1)

#     def subtotal(self):
#         return self.product.price * self.quantity

#     def __str__(self):
#         return f'{self.quantity} x {self.product.name}'

# class Profile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     phone = models.CharField(max_length=20, blank=True)

#     def __str__(self):
#         return self.user.username
