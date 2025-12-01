from django.contrib import admin
from .models import Participante, Evento


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data', 'ativo', 'total_participantes')
    list_filter = ('ativo', 'data')
    search_fields = ('titulo', 'descricao')


admin.site.register(Participante)
