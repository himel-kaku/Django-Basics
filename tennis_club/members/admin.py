from django.contrib import admin
from .models import Member 

# Register your models here.
class AdminViewMember(admin.ModelAdmin):
    list_display=['firstName','lastName']
    prepopulated_fields={"slug": ("firstName","lastName")}

admin.site.register(Member, AdminViewMember)
