from django.urls import path
from . import views

urlpatterns =[
    path("", views.index, name="index"),
    path("fullgist/<str:pk>", views.fullgist, name='fullgist'),
    path("otherpage", views.otherpage, name='otherpage'),
    path("login/", views.login_user, name='login'),
    path("logout/", views.logout_user, name='logout'),
    path("createblog/", views.create_blog, name='createblog'),
    path("register/", views.register_user, name='register'),
]