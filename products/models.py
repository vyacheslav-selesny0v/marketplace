from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата создания'
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
        validators=[
            MinValueValidator(Decimal('0.00'), message='Цена не может быть отрицательной'),
            MaxValueValidator(Decimal('10000000.00'), message='Цена слишком велика')
        ],
        verbose_name='Цена'
    )
    category = models.ForeignKey(
        'catalog.Category',
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name='Категория'
    )
    store = models.ForeignKey(
        'stores.Store',
        on_delete=models.PROTECT,
        related_name='products',
        verbose_name='Магазин'
    )
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'products'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
    

class ProductVariant(models.Model):
    sku = models.CharField(max_length=100, unique=True, verbose_name='Артикул')
    attributes = models.JSONField(default=dict, verbose_name='Атрибуты')
    stock_qty = models.PositiveIntegerField(default=0, verbose_name='Количество')
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name='Цена варианта (если отличается)'
    )
    product = models.ForeignKey(
        'products.Product',
        on_delete=models.CASCADE,
        related_name='variants',
        verbose_name='Товар'
    )

    class Meta:
        verbose_name_plural = 'Варианты товаров'

    def __str__(self):
        return f"{self.product.name} - {self.sku}"
    
    @property
    def final_price(self) -> Decimal:
        """Возвращает цену варианта или базовую цену товара"""
        return self.price or self.product.price