from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import first_table
from .forms import ProjectForm
# when submit button is pressed we have to move to home page . but when we give link in button tag it will not work . In such case redirect will be used

# # Create your views here.

#1. def printHello(request):
#     return render(request,'projects.html')

# projectlist=[
#     {'id':1,'title':"calculator",'desc':'abc'},
#     {'id':2,'title':"ott",'desc':'ijk'},
#     {'id':3,'title':"food ordering",'desc':'xyz'}


# ]
# def projects(request):
#     context={"projects":projectlist}
#     return render (request,'projects.html',context)

#2. def projects(request):
#     a=10
#     b=20
#     c=30
#     context={'val1':a,'val2':b,'val3':c}
#     return render(request,'projects.html',context)

# def project(request,i):
#     return render(request,'project.html')

# to generate details when we provide id
# def project(request,i):
#     project={}
#     for x in projectlist:
#         if x["id"]==int(i):
#             project=x
#     return render(request,'singleproject.html',project)
 

def projects(request):
    data=first_table.objects.all()
    context={"value":data}
    return render(request,'project/projects.html',context)

def project(request,i):
    data=first_table.objects.get(id=i)
    context={"abc":data}
    return render(request,'project/project.html',context)

def create_project(request):
    f=ProjectForm()                   # -- object creation
    if request.method=='POST':
        a=ProjectForm(request.POST,request.FILES)
        if a.is_valid():              # -- is valid is used to verify form validation (internal process)
            a.save()
            return redirect("home")
    context={"forms":f}                  #-- to store as a dictionary
    return render (request,'project/create_project.html',context) 

def update_project(request,i):
    data=first_table.objects.get(id=i)
    form=ProjectForm(instance=data)
    if request.method=='POST':
        a=ProjectForm(request.POST,request.FILES,instance=data)
        if a.is_valid():
            a.save()
            return redirect("home")
    context={"forms":form}
    return render(request,"project/create_project.html",context)

def delete_project(request,i):
    data=first_table.objects.get(id=i)
    if request.method=='POST':
        data.delete()
        return redirect("home")
    return render (request,'project/delete_project.html')
   
    