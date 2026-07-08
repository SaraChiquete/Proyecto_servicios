from django.urls import path
from . import views

app_name = "home"

urlpatterns = [
    path('', views.Index.as_view(), name="index"),
    path('list/banks/', views.LinkBank.as_view(), name="list_banks"),
    path('detail/bank/<int:pk>/', views.DetailBank.as_view(), name="detail_bank"),
    path('create/bank/', views.CreateBank.as_view(), name="create_bank"),
    #ACCOUNT
    path('list/account/', views.ListAccount.as_view(), name="list_account"),
    path('detail/account/<int:pk>/', views.DetailAccount.as_view(), name="detail_account"),
    #PAYMENTS
    path('list/payments/', views.ListPayments.as_view(), name="list_payments"),
    path('detail/payments/<int:pk>/', views.DetailPayments.as_view(), name="detail_payments"),
    path('update/payments/<int:pk>/', views.UpdatePayments.as_view(), name="update_payments"),
    path('create/payments/', views.CreatePayments.as_view(), name="create_payments"),
]
