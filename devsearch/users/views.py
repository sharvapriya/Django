from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.contrib.auth.models import User
from .models import Profile
from project.models import first_table
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from .forms import CustomUserCreationForm




# Create your views here.
# def users(request):
#     return HttpResponse('users')

# def printHello(request):
#     return HttpResponse("Hello")

def profiles(request):
    Profiles=Profile.objects.all()
    context={"Profile":Profiles}
    return render(request,'users/profiles.html',context) 
    

def userprofile(request,pk):
    userprofile=Profile.objects.get(id=pk)
    print(userprofile)
    context={"User_Profile":userprofile}
    return render(request,'users/user-profile.html',context)

def loginUser(request):
    # below 3 are used: even after already logged-in , if we press login then it will redirect to profiles page
    page="login"
    if request.user.is_authenticated:
        return redirect('profiles')

    if request.method == 'POST':
        usernamee=request.POST['username']
        passwordd=request.POST['password']
        try:
            user=User.objects.get(username=usernamee)
        except:
            messages.error(request,'Username does not exist')
            
            
        user=authenticate(request,username=usernamee,password=passwordd)
        if user is not None:
            login(request,user)
            return redirect('profiles')
        else:
            messages.error(request,'Username OR password is incorrect')
            
    context={'page':page}
    return render(request,'users/login_user.html',context)
  

def logoutUser(request):

    logout(request)
    messages.success(request,'User was logged out!')
    
    return redirect('home')

def registerUser(request):
   
    page="register"
    form=CustomUserCreationForm

    if request.method == 'POST':
        form=CustomUserCreationForm(request.POST) # Creationform is a predefined form already available in User
        if form.is_valid():
            user=form.save(commit=False)
            user.username=user.username.lower()   #eventhough name entered  in caps it will be converted to lowercase
            user.save()

            messages.success (request,'User account was created!')
           

            login(request,user)
            return redirect('profiles')
        else :
            messages.error (request,'An error has occurred during registration')    
               

    context={'page':page,'form':form}
    return render(request,'users/login_user.html',context)




