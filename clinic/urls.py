from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-patient/', views.add_patient, name='add_patient'),
    path('patients/', views.patient_list, name='patient_list'),
    path('book-appointment/', views.book_appointment, name='book_appointment'),
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('update/<int:pk>/', views.update_appointment, name='update_appointment'),
    path('delete/<int:pk>/', views.delete_appointment, name='delete_appointment'),
]