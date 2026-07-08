from rest_framework import serializers
from django.contrib.auth.models import User #para sacar la tabla de usuarios
from api import models

# USERS SERIALIZER CLASS
class userSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "username", 
            "first_name", 
            "last_name"
        ]

class CreateBankSerializer(serializers.ModelSerializer):
    class Meta:
        model=models.Bank
        fields=[
            "name",
            "address"
        ]

class LinkBankSerializer(serializers.ModelSerializer):
    class Meta:
        model=models.Bank
        fields=[
            "id",
            "name",
            "status"
        ]

class DetailBankSerializer(serializers.ModelSerializer):
    class Meta:
        model=models.Bank
        fields=[
            "id",
            "name",
            "address",
            "timestamp",
            "updated",
            "status"
        ]

class UpdateBankSerializer(serializers.ModelSerializer):
    class Meta:
        model=models.Bank
        fields=[
            "name",
            "address",
            "status"
        ]

#La forma correcta de mandar datos es a través de una vista (ir a views.py)

#ACCOUNT

class ListAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Account
        fields = [
            "id",
            "name",
            "status",
            "bank"
        ]

class DetailAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Account
        fields = "__all__"

#PAYMENTS

class PaymentSerializer(serializers.ModelSerializer):
    accounts_detail = DetailAccountSerializer(source='accounts', many=True, read_only=True)
    user_name = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = models.Payment
        fields = [
            "id",
            "name",
            "accounts",
            "accounts_detail",
            "created_by",
            "user_name"
        ]

class ListPaymentSerializer(PaymentSerializer):
    class Meta(PaymentSerializer.Meta):
        pass

class DetailPaymentSerializer(serializers.ModelSerializer):
    accounts_detail = DetailAccountSerializer(source='accounts', many=True, read_only=True)
    user_name = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = models.Payment
        fields = [
            "id",
            "name",
            "accounts",
            "accounts_detail",
            "created_by",
            "user_name",
            "created_at"
        ]

class UpdatePaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Payment
        fields = [
            "id",
            "name",
            "accounts",
            "created_by"
        ]

class CreatePaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Payment
        fields = [
            "name",
            "accounts",
            "created_by"
        ]