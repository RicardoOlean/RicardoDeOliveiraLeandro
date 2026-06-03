from django.contrib.auth.models import User
from django.db import transaction
from rest_framework import serializers

from .models import Product, StockMovement


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name']


class ProductSerializer(serializers.ModelSerializer):
    current_stock = serializers.IntegerField(source='quantity', read_only=True)

    class Meta:
        model = Product
        fields = [
            'id',
            'name',
            'description',
            'category',
            'material',
            'size',
            'weight',
            'minimum_stock',
            'quantity',
            'current_stock',
            'created_at',
            'updated_at',
        ]

    def validate_name(self, value: str) -> str:
        value = value.strip()
        if not value:
            raise serializers.ValidationError('Informe o nome do produto.')
        return value

    def validate_minimum_stock(self, value: int) -> int:
        if value < 0:
            raise serializers.ValidationError('O estoque mínimo não pode ser negativo.')
        return value

    def validate_quantity(self, value: int) -> int:
        if value < 0:
            raise serializers.ValidationError('A quantidade não pode ser negativa.')
        return value


class StockMovementSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    responsible_name = serializers.CharField(source='responsible.username', read_only=True)
    movement_label = serializers.CharField(source='get_movement_type_display', read_only=True)

    class Meta:
        model = StockMovement
        fields = [
            'id',
            'product',
            'product_name',
            'movement_type',
            'movement_label',
            'quantity',
            'movement_date',
            'responsible',
            'responsible_name',
            'note',
            'resulting_stock',
            'created_at',
        ]
        read_only_fields = ['responsible', 'resulting_stock', 'created_at']

    def validate_quantity(self, value: int) -> int:
        if value <= 0:
            raise serializers.ValidationError('A quantidade deve ser maior que zero.')
        return value

    def validate(self, attrs):
        product = attrs['product']
        movement_type = attrs['movement_type']
        quantity = attrs['quantity']

        if movement_type == StockMovement.EXIT and quantity > product.quantity:
            raise serializers.ValidationError({'quantity': 'Não há saldo suficiente para essa saída.'})

        return attrs

    def create(self, validated_data):
        request = self.context['request']
        user = request.user

        with transaction.atomic():
            product = Product.objects.select_for_update().get(pk=validated_data['product'].pk)

            if validated_data['movement_type'] == StockMovement.ENTRY:
                product.quantity += validated_data['quantity']
            else:
                product.quantity -= validated_data['quantity']

            product.save(update_fields=['quantity', 'updated_at'])

            movement = StockMovement.objects.create(
                product=product,
                movement_type=validated_data['movement_type'],
                quantity=validated_data['quantity'],
                movement_date=validated_data['movement_date'],
                responsible=user,
                note=validated_data.get('note', ''),
                resulting_stock=product.quantity,
            )

        return movement