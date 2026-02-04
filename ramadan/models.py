from django.db import models


class City(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Shahar nomi")

    def __str__(self):
        return self.name


class RamadanCalendar(models.Model):
    city = models.ForeignKey(
        City,
        on_delete=models.CASCADE,
        related_name="ramadan_days",
        verbose_name="Shahar"
    )
    day = models.DateField(verbose_name="Ramazon kuni")
    sahar_time = models.TimeField(verbose_name="Saharlik vaqti")
    iftar_time = models.TimeField(verbose_name="Iftorlik vaqti")

    class Meta:
        unique_together = ("city", "day")
        ordering = ["day"]
        verbose_name = "Ramazon taqvimi"
        verbose_name_plural = "Ramazon taqvimlari"

    def __str__(self):
        return f"{self.city} | {self.day}"
