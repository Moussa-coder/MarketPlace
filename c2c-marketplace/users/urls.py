from django.urls import path
from .views import MeView, CsrfCookieView

urlpatterns = [
    path('me/', MeView.as_view(), name='me'),
    path('csrf/', CsrfCookieView.as_view(), name='csrf'),
]
