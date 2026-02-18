from django.urls import path
from . import views  # Import the views from the current directory

urlpatterns = [
    # This maps the root of this app to your index view
    path('', views.index, name='index'),
]