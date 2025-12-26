from django.urls import path 
from . import views 

urlpatterns=[
    path('',views.mainIndex, name='index'),
    path('members/', views.membersDetails, name='members'),
    path('members/details/<slug:slug>', views.signleMemberDetails, name='details'),
    path('test/',views.test, name='test')
]