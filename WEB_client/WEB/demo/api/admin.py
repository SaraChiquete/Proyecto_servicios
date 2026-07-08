from django.contrib import admin
from api import models

@admin.register(models.Bank)
class BankAdmin(admin.ModelAdmin):
    list_display=[
        "name",
        "id",
        "timestamp",
        "status"
    ]

@admin.register(models.Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "name",
        "currency",
        "bank",
        "user",
        "status",
    ]
@admin.register(models.Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "name",
        "created_by",
        "created_at",
    ]
    fields = ["name", 
              "accounts",
              "created_by"] 
    