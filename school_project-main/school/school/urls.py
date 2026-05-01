"""
URL configuration for school project.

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
from Materials.views import (MaterialListView, MaterialDetailView, MaterialCreateView, ThreadListView, ThreadDetailView, PostCreateView)
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    # Материалы
    path('materials/', MaterialListView.as_view(), name='material_list'),
    path('materials/<int:pk>/', MaterialDetailView.as_view(), name='material_detail'),
    path('materials/add/', MaterialCreateView.as_view(), name='material_add'),

    # Форум
    path('', include('Materials.urls')),
    path('forum/', ThreadListView.as_view(), name='thread_list'),
    path('forum/<int:pk>/', ThreadDetailView.as_view(), name='thread_detail'),
    path('forum/<int:pk>/reply/', PostCreateView.as_view(), name='post_create'),
]
