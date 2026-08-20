from django.urls import path
from .import views
from app1 import views

urlpatterns=[
    path('',views.home1,name='home1'),
    path('about1/',views.about1,name='about1'),
    path('ourexpertise1/',views.ourexpertise1,name='ourexpertise1'),
    path('career/',views.career,name='career'),
    path('blog/',views.blog,name='blog'),
]