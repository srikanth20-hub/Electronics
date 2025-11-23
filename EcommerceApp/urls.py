from django.conf import settings
from django.conf.urls.static import static

from django.contrib import admin
from django.urls import path,include
from . import views

from proj1.views import home
from .views import shot_list
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home_class,name='home_class'),
    path('home/',views.home,name='home'),
    path('shots/', shot_list, name="shot-list"),
    path('', include('app1.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)