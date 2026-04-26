from django.urls import path
from . import views #import views file from current folder



urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.index, name='dashboard-index'), #importing index function from views,py
    path('staff/', views.staff, name='dashboard-staff'), #importing staff function from views.py
    path('product/', views.product, name='dashboard-product'), #importing staff function from views.py
    path('product/delete/<int:pk>', views.product_delete, name='dashboard-product-delete'), #importing product-delete function from views.py
    path('product/update/<int:pk>', views.product_update, name='dashboard-product-update'), #importing product-update function from views.py
    path('staff/detail/<int:pk>', views.staff_detail, name='dashboard-staff-detail'),#importing staff_detail function
    path('order/', views.order, name='dashboard-order'), #importing staff function from views.py
    path('realtime-data/', views.realtime_data, name='realtime-data'),

]
