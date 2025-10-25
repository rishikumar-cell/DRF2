from django.urls import path
from . import views


urlpatterns = [
    path("new/", views.products_view, name="products_view"),

]