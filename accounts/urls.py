from django.urls import path
from . import views

urlpatterns = [
    path('accregister/',views.accregister,name='accregister'),
    path('acclogin/',views.accloginUser,name='acclogin'),
    path('acclogout/',views.acclogoutUser,name='acclogout'),
    
]   