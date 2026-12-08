from django.contrib import admin
from .models import Equipamento, Tipo, Local

admin.site.register(Tipo)
admin.site.register(Local)
@admin.register(Equipamento)
class EquipamentoAdmin(admin.ModelAdmin):
    list_display = ('id', 'Tipo', 'Local', 'data_compra', 'valor')
    list_filter = ('Tipo', 'Local')
    search_fields = ('Tipo__nome', 'Local__nome')