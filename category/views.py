from django.shortcuts import render, redirect
from django.urls import reverse_lazy

from category.forms import CategoryForm
from category.models import Category
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView

class CategoryGenericListView(ListView):
    model = Category
    template_name = 'category/index.html'
    context_object_name = 'categories'

class CategoryGenericCreateView(CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category/create.html'
    success_url = reverse_lazy('category.index')

class CategoryGenericDetailView(DetailView):
    model = Category
    template_name = 'category/detail.html'
    context_object_name = 'category'

class CategoryGenericEditView(UpdateView):
    model = Category
    form_class = CategoryForm
    template_name = 'category/edit.html'
    success_url = reverse_lazy('category.index')

class CategoryGenericDeleteView(DeleteView):
    model = Category
    template_name = 'category/delete.html'
    success_url = reverse_lazy('category.index')
