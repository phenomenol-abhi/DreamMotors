from django.contrib import admin
from django.utils.html import format_html

from .models import Bike


@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = (
        "image_preview",
        "title",
        "brand",
        "category",
        "price",
        "km_driven",
        "year",
        "is_featured",
        "is_published",
        "updated_at",
    )
    list_filter = ("category", "fuel_type", "is_featured", "is_published", "year")
    search_fields = ("title", "brand", "color", "location", "short_description")
    prepopulated_fields = {"slug": ("brand", "title")}
    list_editable = ("is_featured", "is_published")
    ordering = ("-updated_at",)
    readonly_fields = ("image_preview",)
    fieldsets = (
        ("Bike Details", {
            "fields": ("brand", "title", "slug", "category", "year", "price", "km_driven")
        }),
        ("Specifications", {
            "fields": ("engine_capacity", "fuel_type", "color", "ownership", "location")
        }),
        ("Content", {
            "fields": ("short_description", "description", "image", "image_preview")
        }),
        ("Visibility", {
            "fields": ("is_featured", "is_published")
        }),
    )

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" alt="{}" style="width: 72px; height: 54px; object-fit: cover; border-radius: 8px;" />',
                obj.image.url,
                obj.title,
            )
        if obj.image_url:
            return format_html(
                '<img src="{}" alt="{}" style="width: 72px; height: 54px; object-fit: cover; border-radius: 8px;" />',
                obj.image_url,
                obj.title,
            )
        return "No image"

    image_preview.short_description = "Preview"


admin.site.site_header = "DreamMotors Admin"
admin.site.site_title = "DreamMotors Admin Portal"
admin.site.index_title = "Manage bike listings"
