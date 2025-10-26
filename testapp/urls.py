from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculatorAPIView.as_view(), name='calculation-list'),
    path('calculations/<int:pk>/', views.CalculationDetailAPIView.as_view(), name='calculation-detail'),
]