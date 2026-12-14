from django.urls import path
from . import views

urlpatterns = [
    path('studentRegister/',views.student_register),
    path('sucess/',views.sucess,name='sucess'),
]
