"""
URL configuration for NextGenerationCropManagementAndOptimizationPlatform project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.views.generic import TemplateView

from crop.views import predict_soil_action, \
    predict_crop_action, predict_yield_action, predict_fertilizer_action, predict_soil, predict_crop, predict_yield, \
    predict_fertilizer

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', TemplateView.as_view(template_name='index.html'), name='index'),
    path('index/', TemplateView.as_view(template_name='index.html'), name='index'),

    path('soil/',predict_soil, name='index'),
    path('crop/', predict_crop, name='index'),
    path('yield/', predict_yield, name='index'),
    path('fertilizer/',predict_fertilizer, name='index'),

    path('predictsoil/', predict_soil_action, name='predictaction'),
    path('predictcrop/', predict_crop_action, name='predictaction'),
    path('predictyield/', predict_yield_action, name='predictaction'),
    path('predictfertilizer/', predict_fertilizer_action, name='predictaction'),
]
