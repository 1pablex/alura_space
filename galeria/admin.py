from django.contrib import admin
from .models import Fotografia


class ListandoFotografias(admin.ModelAdmin):
    list_display = ('id', 'nome', 'legenda', 'publicada')
    list_display_links = ('id', 'nome','legenda')
    search_fields = ("nome",)
    list_filter = ("categoria","publicada")
    list_editable = ("publicada",)
    list_per_page = 10
    list_date_hierarchy = "data_fotografia"



admin.site.register(Fotografia, ListandoFotografias)
