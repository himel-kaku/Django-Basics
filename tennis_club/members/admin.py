from django.contrib import admin
from .models import Member 

# Register your models here.
class AdminViewMember(admin.ModelAdmin):
    list_display=['firstName','lastName']

admin.site.register(Member, AdminViewMember)
