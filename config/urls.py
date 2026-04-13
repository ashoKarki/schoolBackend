from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.blog.views import BlogViewSet
from apps.pages.views import PageViewSet
from apps.events.views import EventViewSet

router=DefaultRouter()
router.register('blogs',BlogViewSet)
router.register('pages',PageViewSet)
router.register('events',EventViewSet)

urlpatterns=[
path('admin/',admin.site.urls),
path('api/v1/',include(router.urls)),
]
