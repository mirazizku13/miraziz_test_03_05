from django.urls import path

from post import views

urlpatterns = [
    path('', views.list, name='post_list'),
    path('detail/<int:pk>/', views.detail, name='post_detail'),
    path('create/', views.create, name='post_create'),
    path('update/<int:pk>/', views.update, name='post_update'),
    path('delete/<int:pk>/', views.delete, name='post_delete'),
    path('publish/<int:pk>', views.post_publish, name='post_publish'),
    path('add/<int:post_pk>/', views.add_comment, name='add_comment'),
]