from django.db import models

from django.conf import settings


class Store(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    is_approved = models.BooleanField(default=False)
    owner = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        related_name="store",
        on_delete=models.PROTECT,
    )

    class Meta:
        verbose_name_plural = 'stores'
    
    def __str__(self):
        return self.name