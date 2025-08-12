from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path("",views.userRegistration,name='register'),
    # path("login/",views.loginUser,name='login'),
    # path("logout/",views.logOut,name='logout'),
    # path("register/",views.register,name='register'),
    path("createbook",views.createBook,name='createbook'),
    path("author/",views.CreateAuthor,name='author'),
    path('listview/',views.listBook,name='listbook'),
    path('list/', views.listBook, name='list'),
    path('detailedview/<int:book_id>/',views.detailsview,name='details'),
    path('update/<int:book_id>/',views.UpdateBook,name='update'),
    path('delete/<int:book_id>/',views.delete,name='delete'),
    # path('update_author/<int:author_id>',views.UpdateAuthor,name='update_author')
    path('base',views.index),
    path('search_book/',views.search_by_book,name='searchbook'),
    path('register/', views.userRegistration, name='register'),
    path('login/', views.login_page, name='login'),
    path('admin_view/', views.admin_view, name='admin_view'),
    path('user_admin/', views.UserlistBook, name='user_view'),
    path("logout/", views.logout_view, name='logout'),


]