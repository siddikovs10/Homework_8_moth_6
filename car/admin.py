from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Brand, Car, Comment


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'country')
    list_display_links = ('id', 'name')
    search_fields = ('name',)


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ('text', 'user')


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'brand', 'price', 'get_image')
    list_display_links = ('id', 'name')
    list_filter = ('brand',)
    list_editable = ('brand', 'price')
    search_fields = ('name', 'description', 'brand__name')
    list_per_page = 5
    inlines = [CommentInline]

    fieldsets = (
        ('Asosiy maʼlumotlar', {
            'fields': ('brand', 'name', 'price')
        }),
        ('Qoʻshimcha maʼlumotlar', {
            'fields': ('image', 'description'),
            'classes': ('collapse',),
        }),
    )

    def get_image(self, cars):
        if cars.image:
            return mark_safe(f'<img src="{cars.image.url}" width="150" >')
        return '-'

    get_image.short_description = 'Picture'
