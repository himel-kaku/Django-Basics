from django.shortcuts import render
from django.http import HttpResponse 
from django.template import loader
from .models import Member

# Create your views here.
def mainIndex(request):
    template=loader.get_template('index.html')
    return HttpResponse(template.render())

def membersDetails(request):
    members=Member.objects.all().values()
    template=loader.get_template('memberDetails.html')
    context={
        'memberList':members
    }
    return HttpResponse(template.render(context,request))

def signleMemberDetails(request,slug):
    member=Member.objects.get(slug=slug)
    template=loader.get_template('details.html')
    context={
        'member':member
    }
    return HttpResponse(template.render(context,request))

def test(request):
    template=loader.get_template('test.html')
    return HttpResponse(template.render())