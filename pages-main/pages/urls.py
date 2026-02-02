from django.urls import path
from .views import HomePage, AboutPage

#create your route here
urlpatterns = [
    path('',HomePage.as_view(), name = 'home'),
    path('about/',AboutPage.as_view(), name = 'about')
]