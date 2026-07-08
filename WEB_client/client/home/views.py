from django.shortcuts import render, redirect
from django.views import generic
import requests
from . import forms

class CreateBank(generic.View):
    template_name = "home/create_bank.html"
    context = {}
    url_post = "http://127.0.0.1:8000/api/v2/create/bank/"
    payload = {}
    form_class = forms.CreateBankForm()

    def get(self, request):
        self.context={"form": self.form_class}
        return render(request, self.template_name, self.context)
    def post(self, request):
        payload = {
            "name": request.POST.get("name"),
            "address": request.POST.get("address")
        }
        requests.post( url=self.url_post,json=payload)
        return redirect("home:list_banks")
    
class Index(generic.View):
    template_name = "home/index.html"
    context = {}
    url_base = "http://127.0.0.1:8000/api/v1/users/list/"
    response = None #Reciba la url del servicio (localhost api) 
    def get(self, request):
        self.response = requests.get(
            url=self.url_base).json()
        self.context = {"users": self.response}
        return render(request,self.template_name,self.context)
    
    
class LinkBank(generic.View):
    template_name = "home/list_banks.html"
    context  = {}
    response = None
    url_base ="http://127.0.0.1:8000/api/v1/list/banks/"

    def get(self, request):
        response = requests.get(url=self.url_base)

        print("STATUS:", response.status_code)
        print("CONTENIDO:")
        print(response.text)

        self.response = response.json()
        self.context = {"banks": self.response}

        return render(request, self.template_name, self.context)

    
class DetailBank(generic.View):
    template_name = "home/detail_bank.html"
    context = {}
    response = None
    url_base = "http://localhost:8000/api/v1/detail/bank/"

    def get(self, request, pk):
        url = f"{self.url_base}{pk}" #Concatena y pone un número junto  a una diagonal
        self.response = requests.get(url=url).json()
        self.context = { "bank": self.response }
        return render(request, self.template_name, self.context)
    
class ListAccount(generic.View):
    template_name = "home/list_account.html"
    context  = {}
    response = None
    url_base ="http://127.0.0.1:8000/api/v1/list/account/"

    def get(self, request):
        response = requests.get(url=self.url_base)

        print("STATUS:", response.status_code)
        print("CONTENIDO:")
        print(response.text)

        self.response = response.json()
        self.context = {"accounts": self.response}

        return render(request, self.template_name, self.context)

class DetailAccount(generic.View):
    template_name = "home/detail_account.html"
    context = {}
    response = None
    url_base = "http://localhost:8000/api/v1/detail/account/"

    def get(self, request, pk):
        url = f"{self.url_base}{pk}"  #Concatena y pone un número junto  a una diagonal
        self.response = requests.get(url=url).json()
        self.context = { "account": self.response }
        return render(request, self.template_name, self.context)
    
class ListPayments(generic.View):
    template_name = "home/list_payments.html"
    context  = {}
    response = None
    url_base ="http://127.0.0.1:8000/api/v2/list/payments/"
    url_tipo_cambio = "http://localhost:8000/api/v1/banxico_service/tipo_cambio/pesos_dolar/"

    def get(self, request):
        response = requests.get(url=self.url_base)
        print("STATUS:", response.status_code)
        print("CONTENIDO:")
        print(response.text)
        self.response = response.json()
        self.tipo_cambio = requests.get(url=self.url_tipo_cambio).json()
        self.context = {"payments": self.response}
        return render(request, self.template_name, self.context)

class DetailPayments(generic.View):
    template_name = "home/detail_payments.html"
    context = {}
    response = None
    url_base = "http://127.0.0.1:8000/api/v2/detail/payments/"

    def get(self, request, pk):
        url = f"{self.url_base}{pk}"
        self.response = requests.get(url=url).json()
        self.context = { "payments": self.response }
        return render(request, self.template_name, self.context)
    
class UpdatePayments(generic.View):
    template_name = "home/update_payments.html"
    url_detail = "http://127.0.0.1:8000/api/v2/detail/payments/"
    url_update = "http://127.0.0.1:8000/api/v2/update/payments/"

    def get(self, request, pk):
        response = requests.get(url=f"{self.url_detail}{pk}").json()
        context = {"payment": response}
        return render(request, self.template_name, context)
    def post(self, request, pk):
        # Get current payment to preserve accounts if not being updated
        current_payment = requests.get(url=f"{self.url_detail}{pk}").json()
        accounts = request.POST.getlist("accounts") or current_payment.get("accounts", [])
        
        payload = {
            "name": request.POST.get("name"),
            "accounts": accounts,
            "created_by": current_payment.get("created_by")
        }
        requests.put(url=f"{self.url_update}{pk}/", json=payload)
        return redirect("home:list_payments")
    
"""
class CreatePayments(generic.View):
    template_name = "home/create_payments.html"
    context = {}
    url_post = "http://127.0.0.1:8000/api/v2/create/payments/"
    payload = {}
    forms_class = forms.CreatePaymentsForm()
    def get(self, request):
        form = self.forms_class()
        return render(request, self.template_name, {"form": form})
    def post(self, request):
        payload = { # payload = carga útil / de datos
            "name": request.POST.get("name"),
            "accounts": request.POST.get("accounts"),
            "created_by": request.POST.get("created_by"), 
        }
        # Aquí se usa la librería requests
        requests.post(self.url_post, json=payload)
        return redirect("home:list_payments")
"""
"""
from .forms import CreatePaymentsForm

class CreatePayments(generic.View):
    template_name = "home/create_payments.html"

    url_create = "http://127.0.0.1:8000/api/v2/create/payments/"
    url_accounts = "http://127.0.0.1:8000/api/v1/list/account/"
    url_users = "http://127.0.0.1:8000/api/v1/users/list/"

    def get(self, request):
        accounts = requests.get(self.url_accounts).json()
        users = requests.get(self.url_users).json()
        form = CreatePaymentsForm()
        form.fields["accounts"].choices = [
            (acc["id"], acc["name"]) for acc in accounts
        ]
        form.fields["created_by"].choices = [
            (user["id"], user["username"]) for user in users
        ]
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        accounts = requests.get(self.url_accounts).json()
        users = requests.get(self.url_users).json()
        form = CreatePaymentsForm(request.POST)
        form.fields["accounts"].choices = [
            (acc["id"], acc["name"]) for acc in accounts
        ]
        form.fields["created_by"].choices = [
            (user["id"], user["username"]) for user in users
        ]
        if form.is_valid():
            payload = {
                "name": form.cleaned_data["name"],
                "accounts": form.cleaned_data["accounts"],
                "created_by": form.cleaned_data["created_by"],
            }
            requests.post(self.url_create, json=payload)
            return redirect("home:list_payments")
        return render(request, self.template_name, {"form": form})
"""
# realizado en clase  
class CreatePayments(generic.View):
    template_name = "home/create_payments.html"   
    url_create = "http://127.0.0.1:8000/api/v2/create/payments/"
    url_accounts = "http://127.0.0.1:8000/api/v1/list/account/"    
    #url_users = "http://127.0.0.1:8000/api/v1/users/list/"
    response = {}
    payload = {}
    def get(self, request):
        accounts_response = requests.get(self.url_accounts)
        accounts = []
        if accounts_response.status_code == 200:
            accounts = accounts_response.json()  # suponiendo que devuelve JSON con las cuentas
        form = forms.CreatePaymentsForm()
        self.context = {
            "form": form,
            "accounts": accounts
        }
        return render(request, self.template_name, self.context)

    def post(self, request):
        self.payload = {
            "name": request.POST.get("name"),
            "accounts": request.POST.getlist("accounts"),
            "created_by": request.POST.get("created_by"),
        }
        self.response = requests.post(url=self.url_create, json=self.payload)
        return redirect("home:list_payments")
