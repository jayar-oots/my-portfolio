"""
URL configuration for portfolio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from django.urls import path
from . import views

app_name = "owner"

urlpatterns = [
    path("login/", views.OwnerLoginView.as_view(), name="login"),
    path("logout/", views.OwnerLogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("profile/", views.manage_profile, name="profile"),
    
    path("skills/", views.skill_list, name="skill_list"),
    path("projects/", views.project_list, name="project_list"),
    path("experience/", views.experience_list, name="experience_list"),
    path("education/", views.education_list, name="education_list"),
    path("certifications/", views.certification_list, name="certification_list"),
    path("messages/", views.message_list, name="message_list"),
]
