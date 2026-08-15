from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Profile, Category, Customer, Product, Invoice

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Inventory Permissions", {"fields": ("is_manager",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Inventory Permissions", {"fields": ("email", "is_manager")}),
    )

admin.site.register(Profile)
admin.site.register(Category)
admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Invoice)
