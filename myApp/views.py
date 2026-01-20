from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.contrib.auth import update_session_auth_hash

# Create your views here.
 #authenticate code

@login_required
def homePage(request):
    return render (request, 'home.html')

def signupPage(request):
    if request.method=="POST":
        fullname=request.POST.get('fullname')
        Username=request.POST.get('Username')
        Email=request.POST.get('Email')
        Password=request.POST.get('Password')
        Confirm_password=request.POST.get('Confirm_password')
        user_types=request.POST.get('user_types')

        user_exist=customUser.objects.filter(username=Username).exists()
        if user_exist:
            messages.warning(request, "Username Already Exist")
            return redirect('signup')
        
        if Password==Confirm_password:
            customUser.objects.create_user(
                full_name=fullname,
                username=Username,
                email=Email,
                password=Password,
                user_types=user_types,

            )
            messages.success(request, "Succesfully Account Created")
            return redirect('login')
        else:
             messages.warning(request, "Password Didnt Match")
             return redirect('signup')
    return render(request, 'auth/signup.html')

def loginPage(request):
    if request.method=="POST":
        Username=request.POST.get('Username')
        Password=request.POST.get('Password')

        user=authenticate(request, username=Username, password=Password)

        if user:
            login(request, user)
            messages.success(request, "Succesfully Account Login")
            return redirect ('home')
        else:
            messages.warning(request, "Invalid Credentials")
            return redirect('login')
    return render(request, 'auth/login.html')

def logoutPage(request):
    logout(request)
    messages.success(request, "Succesfully Account Logout")
    return redirect('login')
@login_required
def changepasswordPage(request):
    current_user=request.user

    if request.method=="POST":
        Current_Password=request.POST.get('Current_Password')
        New_Password=request.POST.get('New_Password')
        Confirm_Password=request.POST.get('Confirm_Password')

        if check_password(Current_Password,current_user.password):
            if New_Password == Confirm_Password:
                current_user.set_password(New_Password)
                current_user.save()
                update_session_auth_hash(request, current_user)
                return redirect('home')
    return render (request, 'auth/changepassword.html')



#jobmodel crud
@login_required
def jobPage(request):
    user=request.user
    if user.user_types == 'recruiter':
        Job=JobModel.objects.filter(user=request.user)  #ekhane user define kore just bollam usertype recruiter hole gilter naile all
    else:
        Job=JobModel.objects.all()                                          # Job=JobModel.objects.filter(user=request.user)        #ekhane request.user built in     #Job=JobModel.objects.all() etar jaygar only filter kore shudhu recruiter dekhabo
    return render(request, 'joblist.html', {'jobs':Job})
@login_required
def addjobPage(request):
    if request.method=="POST":
        title=request.POST.get('title')
        company=request.POST.get('company')
        location=request.POST.get('location')
        salary=request.POST.get('salary')
        description=request.POST.get('description')
        img=request.FILES.get('img')
        job_creator=request.user

        JobModel.objects.create(
            title=title,
            company=company,
            location=location,
            salary=salary,
            description=description,
            img=img,
            user=job_creator,
        )
        return redirect('job')
    return render(request, 'addjobs.html')
def editjobPage(request, id):
    data=JobModel.objects.get(id=id)
    if request.method=="POST":
        title=request.POST.get('title')
        company=request.POST.get('company')
        location=request.POST.get('location')
        salary=request.POST.get('salary')
        description=request.POST.get('description')
        img=request.FILES.get('img')
        job_creator=request.user

       
        data.title=title
        data.company=company
        data.location=location
        data.salary=salary
        data.description=description
        if img:
            data.img=img
        data.user=job_creator
        data.save()
        return redirect('job')
    return render(request, 'editjobs.html', {'vdata':data})
def deletejobPage(request, id):
    JobModel.objects.get(id=id).delete()
    return redirect('job')


#ekhane shob page e login required & meesages show hobe 
