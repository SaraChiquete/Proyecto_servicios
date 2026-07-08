from django.urls import path
from api import views

app_name = "api"

urlpatterns = [
    path('v1/users/list/', views.UserList.as_view(), name='user_list'), #se puede poner ''
    # SERVICES BANK
    path('v1/list/banks/', views.ListBankAPIView.as_view(), name="list_banks"),
    path('v1/detail/bank/<int:pk>', views.DetailBankAPIView.as_view(), name="detail_bank"),
    path('v2/create/bank/', views.CreateBankAPIView.as_view(), name="create_bank"),
    # ACCOUNT
    path('v1/list/account/', views.ListAccountAPIView.as_view(), name="list_account"),
    path('v1/detail/account/<int:pk>', views.DetailAccountAPIView.as_view(), name="detail_account"),
    #PAYMENTS
    path('v2/list/payments/', views.ListPaymentAPIView.as_view(), name="list_payments"),
    path('v2/detail/payments/<int:pk>', views.DetailPaymentsAPIView.as_view(), name="detail_payments"),
    path('v2/update/payments/<int:pk>', views.UpdatePaymentsAPIView.as_view(), name="update_payments"),
    path('v2/create/payments/', views.CreatePaymentsAPIView.as_view(), name="create_payments"),
    
    #BANXICO
    path('v1/banxico_service/tipo_cambio/pesos_dolar/', views.TipoCambioAPIView.as_view(), name="tipo_cambio_pesos_dolar"),
    
]
