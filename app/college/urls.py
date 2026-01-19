from django.contrib import admin
from django.urls import path,include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.college_list,name='college_list'),
    path('profile/',views.profile_view,name='profile'),
    path('saved/<int:college_id>/',views.saved_view,name='saved'),
    path('remove/<int:college_id>/',views.remove_view,name='removed'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)