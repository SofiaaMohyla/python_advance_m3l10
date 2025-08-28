from django.db import models


class Photo(models.Model):
    title = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="Назва"
    )
    description = models.TextField(
        blank=True,
        verbose_name="Опис"
    )
    image = models.ImageField(
        upload_to="photos/",
        verbose_name="Зображення"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата завантаження"
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Фото"
        verbose_name_plural = "Фото"

    def __str__(self):
        return self.title or f"Фото #{self.pk}"
