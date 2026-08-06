from django.urls import path
from myapp.views import *

urlpatterns = [
    path('', index, name='home'),
    path('portfolio/', portfolio_details, name='portfolio'),
    path('services/', services, name='services'),
    path('team/', team, name='team'),
    path('team/<int:id>/', team_detail, name='team_detail'),
    path('single/<int:id>/', single_portfolio, name='single'),
    path('filter/<int:id>/', filter_index, name='filter'),  
]