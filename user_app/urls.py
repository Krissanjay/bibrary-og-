from django.urls import path, include
from . import views

urlpatterns = [
   path("",views.listBook,name='listbook'),
   path("user/details/<int:book_id>/",views.detailsview,name='userdetailsview'),
   path("user/searchbook/",views.search_by_book,name='searchbookuser'),
   path("add_to_cart/<int:book_id>/",views.add_cart,name='addtocart'),
   path("viewcart/",views.view_cart,name='viewcart'),
   path("increase_quantity/<int:item_id>/",views.increase_quantity,name='increase_quantity'),
   path("decrease_quantity/<int:item_id>/", views.decrease_quantity, name='decrease_quantity'),
   path("remove_from_cart/<int:item_id>/",views.remove_from_cart,name='remove_cart'),
   path('create_checkout_session',views.create_checkout_session,name='create_checkout_session'),
   path('success/',views.success,name='success'),
   path('cancel/',views.cancel,name='cancel'),

]