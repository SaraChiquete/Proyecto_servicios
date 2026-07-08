from django import forms

"""
class CreateBankForm(forms.Form):
    name = forms.CharField(max_length=32, widget=forms.TextInput(attrs={"type": "text", "class":"form-control", "placeholder":"Generic Bank Name"}))
    address = forms.CharField(max_length=64, widget=forms.TextInput(attrs= {"type": "text", "class":"form-control", "placeholder":"Generic Bank Name"}))
"""

class CreateBankForm(forms.Form):
    name = forms.CharField(
        max_length=32,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Bank Name"
        })
    )
    address = forms.CharField(
        max_length=64,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Bank Address"
        })
    )
"""
class CreatePaymentsForm(forms.Form):
    name = forms.CharField(max_length=32, widget=forms.TextInput(attrs={"type": "text", "class":"form-control", "placeholder":"Name"}))
    accounts = forms.CharField(widget=forms.SelectMultiple(attrs={"class":"form-control", "placeholder":"Accounts"}))
    created_by = forms.ModelChoiceField(queryset=User.objects.all(), widget=forms.Select(attrs={"class":"form-control"}))
"""
# Para un campo FK se usa ModelChoiceField

# ModelMultipleChoiceField → genera un selector múltiple con todas las cuentas de la tabla Account.
# ModelChoiceField → genera un dropdown con todos los usuarios de auth_user.
# ModelForm → conecta directamente con tu modelo Payment, así que al hacer form.save() se guarda en la base de datos.
from django import forms

class CreatePaymentsForm(forms.Form):
    name = forms.CharField(
        max_length=64,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Payment name"
        })
    )
    accounts = forms.MultipleChoiceField(
        choices=[],
        widget=forms.SelectMultiple(attrs={
            "class": "form-control"
        })
    )
    created_by = forms.ChoiceField(
        choices=[],
        widget=forms.Select(attrs={
            "class": "form-control"
        })
    )