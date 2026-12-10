"""
URL configuration for djangorf project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from drf_yasg import openapi
from drf_yasg.views import get_schema_view

from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from biblio_hub import views

vista_esquema = get_schema_view(
    openapi.Info(
        title='Documentación API Biblio_Hub',
        default_version='v1.0.0',
        description="Descripción general de los endpoints disponibles en Biblio_Hub",
        contact=openapi.Contact(name='Erick Bailey', email='baileytorch@gmail.com')
    ),
    public=True
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.bienvenida, name='bienvenida'),
    path('biblio_hub/', include('biblio_hub.urls')),
    
    path('accounts/', include('django.contrib.auth.urls')),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # path('registro/', views.registro, name='registro'),

    path("swagger/", vista_esquema.with_ui("swagger"), name="swagger"),
    path("redoc/", vista_esquema.with_ui("redoc"), name="redoc"),
]
