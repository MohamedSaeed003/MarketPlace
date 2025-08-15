from django.urls import path
from product.views import product_list, all_product, landing_page, create_product, show_product, delete_product, update_product

urlpatterns = [
    path('', landing_page, name='landing_page'),
    # path('<int:id>/', product_list, name='product_list'),
    path('showall/', all_product, name='all_product'),

    path('create/', create_product, name='create_product'),

    path('show/<int:id>/', show_product, name='show_product'),
    path('delete/<int:id>/', delete_product, name='delete_product'),
    path('update/<int:id>/', update_product, name='update_product'),

]