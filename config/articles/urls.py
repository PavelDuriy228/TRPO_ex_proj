from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome),
    path('articles', views.article_list),
    path('articles/create', views.article_create),
    path('articles/<int:id>/edit', views.article_edit),
]
