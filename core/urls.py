"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api import views

router_v2 = DefaultRouter()
router_v2.register(r'projects', views.ProjectViewSetV2, basename='v2-projects')
router_v2.register(r'tasks', views.TaskViewSetV2, basename='v2-tasks')

from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
   openapi.Info(title="ToDo API", default_version='v1'),
   public=True,
   permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.InfoView.as_view(), name='home'),
    path('api/ping/', views.PingView.as_view()),
    path('api/info/', views.InfoView.as_view()),
    path('api/projects/', views.ProjectListCreateView.as_view()),
    path('api/projects/<int:pk>/', views.ProjectDetailView.as_view()),
    path('api/projects/<int:project_id>/tasks/', views.ProjectTaskView.as_view()),
    path('api/tasks/', views.TaskListCreateView.as_view()),
    path('api/tasks/<int:pk>/', views.TaskDetailView.as_view()),
    path('api/v2/', include(router_v2.urls)),
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0)),
    path('api/schema/', schema_view.without_ui(cache_timeout=0)),
]

