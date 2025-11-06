from django.urls import path
from .views import index, classify

urlpatterns = [
    path('', index, name='index'),
    path('classify/', classify, name='classify'),
]
