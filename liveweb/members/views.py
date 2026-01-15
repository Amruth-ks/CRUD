from django.shortcuts import render

# Create your views here.
from django.http import HttpResponseRedirect
from django.urls import reverse

from django.http import HttpResponse

from django.template import loader

from .models import Members

# def index(request):
#   template = loader.get_template('first.html')
#   return HttpResponse(template.render())

def index(request):
  mymembers = Members.objects.all().values()
  output = ""
  for x in mymembers:
    output += x["firstname"]
  return HttpResponse(output)



def second(request):
  template = loader.get_template('second.html')
  return HttpResponse(template.render())

def third(request):
  template = loader.get_template('third.html')
  return HttpResponse(template.render())

def fun(request):
  template = loader.get_template('fun.html')
  return HttpResponse(template.render())


def last(request):
  mymembers = Members.objects.all().values()
  template = loader.get_template('last.html')
  context = {
    'mymembers': mymembers,
  }
  return HttpResponse(template.render(context, request))

def add(request):
  template = loader.get_template('add.html')
  return HttpResponse(template.render({}, request))
  
def addrecord(request):
  x = request.POST['first']
  y = request.POST['last']
  member = Members(firstname=x, lastname=y)
  member.save()
 
  return HttpResponseRedirect(reverse('end'))

def delete(request, id):
  member = Members.objects.get(id=id)
  member.delete()
 
  return HttpResponseRedirect(reverse('end'))

def update(request, id):
  mymember = Members.objects.get(id=id)
  template = loader.get_template('update.html')
  context = {
    'mymember': mymember,
  }
  return HttpResponse(template.render(context, request))


def updaterecord(request, id):
  first = request.POST['first']
  last = request.POST['last']
  member = Members.objects.get(id=id)
  member.firstname = first
  member.lastname = last
  member.save()
  return HttpResponseRedirect(reverse('end'))
