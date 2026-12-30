from django.urls import path
from .views import *

urlpatterns = [

    path("", MenuListView.as_view(), name="menu_list"),

    path("menu/<int:pk>/", MenuDetailView.as_view(),
         name="menu_detail"),

    path("menu/add/", MenuCreateView.as_view(),
         name="menu_create"),

    path("menu/update/<int:pk>/", MenuUpdateView.as_view(),
         name="menu_update"),

    path("menu/delete/<int:pk>/", MenuDeleteView.as_view(),
         name="menu_delete"),
]