from django.urls import path
from cases import views
urlpatterns=[path('api/cases/',views.cases),path('api/cases/<int:pk>/',views.detail),path('api/cases/<int:pk>/argument/',views.argument),path('api/cases/<int:pk>/verdict/',views.verdict)]
