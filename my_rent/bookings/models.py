from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q


class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Pending'
        CONFIRMED = 'confirmed', 'Confirmed'
        CANCELED = 'canceled', 'Canceled'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    listing = models.ForeignKey(
        'listings.Listing',
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    start_date = models.DateField()
    end_date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):

        # Проверка порядка дат
        if self.start_date >= self.end_date:
            raise ValidationError(
                {'end_date': 'Дата окончания должна быть позже даты начала.'}
            )

        # Проверка пересечений дат
        overlapping_bookings = Booking.objects.filter(
            listing=self.listing,
            status__in=[self.Status.PENDING, self.Status.CONFIRMED]
        ).exclude(id=self.id).filter(
            Q(start_date__lt=self.end_date) &
            Q(end_date__gt=self.start_date)
        )

        if overlapping_bookings.exists():
            raise ValidationError(
                'Выбранные даты уже заняты для этого объявления.'
            )

    def save(self, *args, **kwargs):
        # Запускаем полную валидацию перед сохранением
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f'Booking #{self.id}: {self.user} → {self.listing}'