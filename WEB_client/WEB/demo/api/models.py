from django.db import models
from django.contrib.auth.models import User #+

class Bank(models.Model):
    name=models.CharField(default = "Generic Bank Name", max_length = 32)
    address=models.CharField(default = "Generic Bank Address", max_length = 64)
    timestamp=models.DateField(auto_now = False,auto_now_add = True)
    updated=models.DateField(auto_now = True,auto_now_add = False)
    status=models.BooleanField(default = True)

    def __str__(self):
        return self.name

CURRENCIES = (
    ('MXN', 'Peso Mexicano'),
    ('USD', 'Dólar Estadounidense'),
    ('EUR', 'Euro'),
)

class Account(models.Model):
    name=models.CharField(default="Generic Bank Name", max_length = 64)
    currency=models.CharField(max_length=18, choices=CURRENCIES)
    bank=models.ForeignKey(Bank, on_delete=models.CASCADE)
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    status=models.BooleanField(default=True)
    timestamp=models.DateField(auto_now=False, auto_now_add=True)
    updated=models.DateField(auto_now=True, auto_now_add=False)

    def __str__(self):
        return self.name

class Payment(models.Model):
    name = models.CharField(max_length = 64, verbose_name="Nombre del Pago")
    accounts = models.ManyToManyField(Account, verbose_name="Cuentas", related_name = "payment")
    created_by = models.ForeignKey(User, related_name = "payments", on_delete = models.CASCADE )
    created_at = models.DateTimeField(auto_now = False, auto_now_add = True)

    def __str__(self):
        return self.name
    