from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


class Review(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    listing = models.ForeignKey(
        'listings.Listing',
        on_delete=models.CASCADE,
        related_name='reviews'
    )

    rating = models.PositiveSmallIntegerField()
    text = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'listing')

    def clean(self):
        # Рейтинг 1–5
        if not (1 <= self.rating <= 5):
            raise ValidationError({'rating': 'Рейтинг должен быть от 1 до 5.'})

        # было ли бронирование
        from my_rent.bookings.models import Booking

        has_booking = Booking.objects.filter(
            user=self.user,
            listing=self.listing,
            status=Booking.Status.CONFIRMED
        ).exists()

        if not has_booking:
            raise ValidationError(
                'Нельзя оставить отзыв без подтверждённого бронирования.'
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f'Review {self.rating}/5 — {self.listing}'