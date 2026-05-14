
from django.contrib import admin
from django.urls import path, include

from .views import lista , detalhes

app_name = 'livros'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('lista/' , lista , name='lista'),
     path('detalhes/' , detalhes , name='detalhes'),
    
]


