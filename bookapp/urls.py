from django.urls import path
from . import views

urlpatterns = [
    path('',views.creatBook,name='create'),
    path('details/<int:book_id>/',views.detailsView,name='details'),
    path('update/<int:book_id>/',views.updateBook,name='update'),
    path('delete/<int:book_id>/',views.deleteBook,name='delete'),
    path('author/',views.creatAuthor,name='author'),
    path('index/',views.index,name='index'),
    path('books/', views.bookList, name='booklist'),
    path('search/', views.searchBook, name='search'),
    # path('register0/', views.register, name='register0'),
    # path('login0/', views.loginUser, name='login0'),
    path('logout/', views.logoutUser, name='logout'),
    path('home/', views.homePage, name='home'),
    path('register/',views.registerUser,name='register'),
    path('login/',views.loginPage,name='login'),
    path('admin_view/',views.adminView,name='admin_view'),
    path('user_view/',views.userView,name='user_view'),
]