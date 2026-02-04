from django.urls import path
from .views import main_page, full_calendar

urlpatterns = [
    path('', main_page, name='main-page'),
    path('full_calendar/', full_calendar, name='full-calendar'),
]
