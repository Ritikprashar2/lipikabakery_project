from django.contrib import admin
from .models import NavItem, Category, News, Product, CartItem, Order, ContactMessage, BakeryProfile

@admin.register(NavItem)
class NavItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'url', 'order')
    ordering = ('order',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {"slug": ("name",)}

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug')
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'sold', 'rating', 'available')
    prepopulated_fields = {"slug": ("name",)}
    list_filter = ('category', 'available')
    search_fields = ('name', 'category')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_amount', 'payment_method', 'status', 'created_at')
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('user', 'email', 'full_name', 'phone')


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'quantity', 'added_at')
    search_fields = ('user', 'product')

# -----------------------------
# ContactMessage Admin
# -----------------------------
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')

# -----------------------------
# BakeryProfile Admin
# -----------------------------
@admin.register(BakeryProfile)
class BakeryProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'city', 'state')
    search_fields = ('user', 'phone', 'city', 'state')







# from django.contrib import admin
# from .models import Product, Order, OrderItem, Profile

# class OrderItemInline(admin.TabularInline):
#     model = OrderItem
#     extra = 0

# @admin.register(Order)
# class OrderAdmin(admin.ModelAdmin):
#     list_display = ('id','user','created_at','paid','status')
#     list_filter = ('paid','status','created_at')
#     inlines = [OrderItemInline]

# admin.site.register(Product)
# admin.site.register(Profile)
