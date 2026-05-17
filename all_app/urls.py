from django.urls import path
from .views import (
    HouseViews,
    StudentPerformanceViews,
    BankViews,
    TitanicViews,
    DiabetesViews,
    MushroomViews,
    AvocadoViews,
    TelecomViews,
)

urlpatterns = [
    path('house/', HouseViews.as_view(), name='house'),
    path('student/', StudentPerformanceViews.as_view(), name='student'),
    path('bank/', BankViews.as_view(), name='bank'),
    path('titanic/', TitanicViews.as_view(), name='titanic'),
    path('diabetes/', DiabetesViews.as_view(), name='diabetes'),
    path('mushroom/', MushroomViews.as_view(), name='mushroom'),
    path('avocado/', AvocadoViews.as_view(), name='avocado'),
    path('telecom/', TelecomViews.as_view(), name='telecom'),
]