from django.urls import path 
from . import views 

urlpatterns=[
    path('members/', views.membersDetails, name='index'),
    path('members/details/<int:id>', views.signleMemberDetails, name='details'),
]