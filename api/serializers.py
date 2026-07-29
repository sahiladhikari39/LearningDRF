from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ('id', 'name', 'description', 'price', 'stock',)

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "The price cannot be 0 or less."
            )
        return value