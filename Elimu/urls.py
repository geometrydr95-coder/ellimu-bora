from django.contrib import admin
from django.urls import path,include
from Elimubora import views



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Elimubora.urls')),
]