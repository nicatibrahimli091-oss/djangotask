from django.urls import path
from .views import signal, home, planets, missions
urlpatterns = [
    path('signal', signal, name='signal'),
    path('', home, name='home'),
    path('planets', planets, name='planets'),
    path('missions', missions, name='missions'),
]