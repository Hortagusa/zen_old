"""
URL configuration for first_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from first_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('single-post/', views.single_post, name='single_post'),
    path('category/', views.category, name='category'),
    path('contact/', views.contact, name='contact'),
    path("about/<int:pk>/", views.about_detail, name="about_detail"),
    path("category/<int:pk>/", views.category_detail, name="category_detail"),
    path("single-post/<int:pk>/", views.single_post_detail, name="single-post_detail"),
]
