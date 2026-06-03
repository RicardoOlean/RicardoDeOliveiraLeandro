from django.conf import settings
from django.db import models


class Product(models.Model):
	name = models.CharField(max_length=120, unique=True)
	description = models.TextField(blank=True)
	category = models.CharField(max_length=80, blank=True)
	material = models.CharField(max_length=80, blank=True)
	size = models.CharField(max_length=40, blank=True)
	weight = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)
	minimum_stock = models.PositiveIntegerField(default=0)
	quantity = models.PositiveIntegerField(default=0)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ['name']

	def __str__(self) -> str:
		return self.name


class StockMovement(models.Model):
	ENTRY = 'entry'
	EXIT = 'exit'
	MOVEMENT_TYPES = [
		(ENTRY, 'Entrada'),
		(EXIT, 'Saída'),
	]

	product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='movements')
	movement_type = models.CharField(max_length=10, choices=MOVEMENT_TYPES)
	quantity = models.PositiveIntegerField()
	movement_date = models.DateField()
	responsible = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.SET_NULL,
		null=True,
		blank=True,
		related_name='stock_movements',
	)
	note = models.TextField(blank=True)
	resulting_stock = models.PositiveIntegerField()
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['-movement_date', '-created_at']

	def __str__(self) -> str:
		return f'{self.product.name} - {self.get_movement_type_display()}'

# Create your models here.
