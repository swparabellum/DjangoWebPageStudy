
from django.contrib import admin
from django.urls import path
import world.views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',world.views.home, name='home'),
    path('add_user/', world.views.add_user, name='add_user'),
]
