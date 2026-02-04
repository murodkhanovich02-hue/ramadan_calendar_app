from django.urls import path

from .views import (
    index,
    monthly_table,
)

app_name = "ramadan"

urlpatterns = [
    # 🏠 Asosiy sahifa (kunlik)
    path("", index, name="index"),

    # 📅 30 kunlik jadval
    path("monthly/", monthly_table, name="monthly"),
]
