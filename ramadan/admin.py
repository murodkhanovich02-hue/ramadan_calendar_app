from django.contrib import admin
from .models import City, RamadanCalendar


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(RamadanCalendar)
class RamadanCalendarAdmin(admin.ModelAdmin):
    list_display = ("city", "day", "sahar_time", "iftar_time")
    list_filter = ("city",)
    search_fields = ("city__name",)
    ordering = ("city", "day")
