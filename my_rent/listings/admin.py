from django.contrib import admin
from .models import Listing


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'title', 'city', 'price',
        'rooms', 'property_type', 'is_active'
    )
    list_filter = ('city', 'property_type', 'is_active')
    search_fields = ('title', 'description')