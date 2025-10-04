from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import CustomUser, Profile, Product, Sale, ActionLog


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'password', 'role']

    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            role=validated_data.get('role', 'user')
        )
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if user and user.is_active:
            data['user'] = user
            return data
        raise serializers.ValidationError("Неверный логин или пароль")


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'role']


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['total_income', 'total_sales_amount']


class ProductSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Product
        fields = ['id', 'user', 'name', 'purchase_price', 'sale_price', 'quantity', 'created_at', 'updated_at']


class SaleSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    product_detail = ProductSerializer(source='product', read_only=True)

    class Meta:
        model = Sale
        fields = ['id', 'user', 'product', 'product_detail', 'quantity', 'created_at']
        read_only_fields = ['user', 'created_at']

    def validate(self, data):
        product = data.get('product')
        qty = data.get('quantity')
        if not product:
            raise serializers.ValidationError("Product is required")
        if qty <= 0:
            raise serializers.ValidationError("Quantity must be positive")
        if product.quantity < qty:
            raise serializers.ValidationError("Not enough product in stock")
        return data

class ActionLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActionLog
        fields = ['id', 'user', 'action', 'object_type', 'object_id', 'timestamp', 'extra']
