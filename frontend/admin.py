from django.contrib import admin
from .models import *

admin.site.register(Story)
admin.site.register(Categoriya)
admin.site.register(Janri)
admin.site.register(Mamlakat)
admin.site.register(Yili)


class MovieVideoInline(admin.TabularInline):
    model = MovieVideo
    extra = 1


@admin.register(Movies)
class MoviesAdmin(admin.ModelAdmin):
    list_display = ("kino_nomi", "janri", "mamlakat", "yil")
    list_filter = ("kino_categoriyasi", "janri", "mamlakat", "yil")
    search_fields = ("kino_nomi", "kino_haqida_qisqacha")
    inlines = [MovieVideoInline]

from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "nomi",
        "narxi",
        "original",
        "mashhur",
    )

    list_filter = ("original", "mashhur")

    search_fields = ("nomi",)


