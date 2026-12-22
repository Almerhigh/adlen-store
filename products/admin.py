from django.contrib import admin
from django.http import request
from .models import Category, Product, ProductImage
from django.utils.html import format_html
from .forms import ProductImageFormSet

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("id",)

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    formset = ProductImageFormSet
    extra = 1
    readonly_fields = ("image_preview",)

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="100" style="border-radius: 8px;" />',
                obj.image.url
            )
        return "No image"

    image_preview.short_description = "Preview"

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
    "id",
    "main_image",
    "name",
    "category",
    "price",
    "stock",
    "is_available",
    "created_at"
    )
    list_filter = ("category", "is_available")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    list_editable = ("price", "stock", "is_available")
    ordering = ("id",)
    readonly_fields = ("created_at", "updated_at")
    inlines = [ProductImageInline]

    @admin.display(description="Photo")
    def main_image(self, obj):
        image = next((img for img in obj.images.all() if img.is_main),None)

        if image:
            return format_html(
                '<img src="{}" width="70" style="border-radius: 6px;" />',
                image.image.url
            )

        return "No image"

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("images")