from django.urls import path

from category.views import CategoryGenericCreateView, CategoryGenericEditView, CategoryGenericDetailView, CategoryGenericListView, CategoryGenericDeleteView

urlpatterns = [
    path('create/', CategoryGenericCreateView.as_view(), name='category.create'),
    path('edit/<int:pk>/', CategoryGenericEditView.as_view(), name='category.edit'),
    path('detail/<int:pk>/', CategoryGenericDetailView.as_view(), name='category.detail'),
    path('', CategoryGenericListView.as_view(), name='category.index'),
    path('delete/<int:pk>/', CategoryGenericDeleteView.as_view(), name='category.delete'),

]