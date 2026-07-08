from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from api import models

from api import serializers
from api import models
from api.banxico_service import BanxicoService



class TipoCambioAPIView(APIView):
    def get(self, request):
        data = BanxicoService.get_tipo_cambio()
        
        return Response(data)
    

class UserList(APIView):
    def get(self, request):
        users = User.objects.all()
        data = serializers.userSerializer(users, many = True) #userSerializer: nombre puesto a la clase en serializers.py | many = True (avisa que vendrán más de uno)
        return Response(data.data) # el ".data" se puede poner aquí o despues de "(users, many = True).data"
         #El API nos responde con el Response (manda un msj)

class ListBankAPIView(APIView):
    def get(self, request):
        banks = models.Bank.objects.all()
        data = serializers.LinkBankSerializer(banks, many = True).data
        return Response(data)

class DetailBankAPIView(APIView):
    def get(self, request, pk):
        bank = models.Bank.objects.get(pk=pk)
        data = serializers.DetailBankSerializer(bank, many = False).data
        return Response(data)

class CreateBankAPIView(generics.CreateAPIView):
    serializer_class = serializers.CreateBankSerializer

class ListAccountAPIView(generics.ListAPIView):
    queryset = models.Account.objects.all()
    serializer_class = serializers.ListAccountSerializer

class DetailAccountAPIView(generics.RetrieveAPIView):
    queryset = models.Account.objects.all() #Saca la consulta
    serializer_class = serializers.DetailAccountSerializer

class ListPaymentAPIView(generics.ListAPIView):
    queryset = models.Payment.objects.all()
    serializer_class = serializers.ListPaymentSerializer

class DetailPaymentsAPIView(generics.RetrieveAPIView):
    queryset = models.Payment.objects.all()
    serializer_class = serializers.DetailPaymentSerializer

class UpdatePaymentsAPIView(generics.UpdateAPIView):
    queryset = models.Payment.objects.all()
    serializer_class = serializers.UpdatePaymentSerializer

class CreatePaymentsAPIView(generics.CreateAPIView):
    serializer_class = serializers.CreatePaymentSerializer

#Create no necesita query