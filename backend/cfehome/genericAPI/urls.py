from django.urls import path
from . import views

urlpatterns = [
       path('', views.product_create_view),
       path("<int:pk>/", views.product_detail_view, name="product-details"),
      path("<int:pk>/update/", views.product_update_api_view, name="product-update"),
      path("<int:pk>/delete/", views.product_delete_apiview),
       path('list/', views.product_list_api_view),
      path('list_create/', views.product_list_create_api_view),
      # #path('', views.product_alt_view),
      #path('<int:pk>/',views.product_alt_view)
     # path("", views.product_mixin_view),
     # path("<int:pk>/", views.product_mixin_view),


]