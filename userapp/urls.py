from django.urls import path
from . import views

urlpatterns = [
    path('details/<int:book_id>/',views.userdetailsView,name='userdetails'),
    path('books/', views.userbookList, name='userbooklist'),
    path('search/', views.usersearchBook, name='usersearch'),
    path('view-cart/', views.viewCart, name='view-cart'),
    path('add-to-cart/<int:book_id>/', views.addtoCart, name='addtocart'),
    path('increase-cart/<int:item_id>/', views.increaseQty, name='increase'),
    path('decrease-cart/<int:item_id>/', views.decreaseQty, name='decrease'),
    path('remove-from-cart/<int:item_id>/', views.removefromCart, name='removecart'),
    path('checkout/', views.createCheckoutSession, name='checkout'),
    path('success/', views.success, name='success'),
    path('cancel/', views.cancel, name='cancel'),
]   