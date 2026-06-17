
from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    path('report/', views.report_disaster, name='report_disaster'),
    
    path('catch_all/', views.catch_all, name='chat'),
    path('doRepoert/', views.doRepoert, name='doReport'),
    # path('volunteer_dashboard/', views.volunteer_dashboard, name='doReport'),
    path("volunteer_dashboard/", views.volunteer_dashboard, name="volunteer_dashboard"),

    
    path("chat/", views.chatbot_response,name="chatbot_response"), 

]

