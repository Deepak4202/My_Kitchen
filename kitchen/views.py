from django.shortcuts import render

from django.views.generic import  ListView,DetailView,CreateView,UpdateView,DeleteView

from django.urls import reverse_lazy

from .models import Menu,FoodCategory


# Create your views here.

class MenuListView(ListView):

    model = Menu
    template_name = "menu_list.html"
    context_object_name = "menu_items"

class MenuDetailView(DetailView):

    model = Menu
    template_name = "menu_detail.html"
    context_object_name = "item"


class MenuCreateView(CreateView):

    model = Menu
    fields = "__all__"
    template_name = "menu_form.html"
    success_url = reverse_lazy("menu_list")


class MenuUpdateView(UpdateView):

    model = Menu
    fields = "__all__"
    template_name = "menu_form.html"
    success_url = reverse_lazy("menu_list")


class MenuDeleteView(DeleteView):

    model = Menu
    template_name = "menu_delete.html"
    context_object_name = "item"
    success_url = reverse_lazy("menu_list")