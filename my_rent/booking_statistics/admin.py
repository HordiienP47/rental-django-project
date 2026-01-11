from django.contrib import admin
from .models import SearchHistory
from .models import ListingView


@admin.register(SearchHistory)
class SearchHistoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'query', 'created_at')
    search_fields = ('query',)

@admin.register(ListingView)
class ListingViewAdmin(admin.ModelAdmin):
    list_display = ('id', 'listing', 'user', 'viewed_at')