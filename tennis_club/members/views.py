from django.shortcuts import render
from django.http import HttpResponse 
from django.template import loader
from .models import Member

# Create your views here.
def index(request):
    memberList =Member.objects.all().values() # return a dict of all members
    template=loader.get_template('memberDetails.html') # don't use 'template/index.html'
    context={
        'memberList':memberList
    }
    return HttpResponse(template.render(context,request))