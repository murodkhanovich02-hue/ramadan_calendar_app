from django.shortcuts import render
from .models import City, RamadanCalendar


# Create your views here.
from datetime import date
from django.shortcuts import render
from .models import RamadanCalendar, City

# test uchun
def main_page(request):
    today = date.today()

    # Hozircha default shahar (keyin dropdown/session qilsa bo‘ladi)
    city = City.objects.filter(name="Olmaliq shahar").first()

    ramadan_day = None

    if city:
        ramadan_day = RamadanCalendar.objects.filter(
            city=city,
            day=today
        ).first()

    context = {
        "city": city,
        "ramadan_day": ramadan_day,
    }

    return render(request, "index.html", context)


def full_calendar(request):
    city_id = 3
    city = City.objects.get(id=city_id)
    calendar = RamadanCalendar.objects.filter(city=city).order_by("day")

    return render(request, "full_calendar.html", {
        "city": city,
        "calendar": calendar
    })
