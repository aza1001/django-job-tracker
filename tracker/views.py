from django.shortcuts import render, redirect, get_object_or_404
from .models import Job, Customer
from .forms import JobForm, CreateUserForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .filters import OrderFilter

from django.contrib.auth.models import Group
from .decorators import unauthenticated_user, allowed_users

@unauthenticated_user
def register_acc(request):
    '''if request.user.is_authenticated:  ##to avoid user from going here using url
        return redirect('job_list')
    else:'''
    form = CreateUserForm()
    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            
            #all new user will get into customer group //admin page
            group = Group.objects.get(name='customer')
            user.groups.add(group)

            ## add user to customer
            Customer.objects.create(
                user=user,
                name=user.username
            )

            messages.success(request, 'Account was created for ' + username)
            return redirect('login_acc')
    

    context = {'form':form}
    return render(request, 'account/register.html', context)

@unauthenticated_user
def login_acc(request):
    '''if request.user.is_authenticated:   ##to avoid user from going here using url
        return redirect('job_list')
    else: '''
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('job_list')
        else:
            messages.info(request, 'Username or Password is incorrect')

    context = {}
    return render(request, 'account/login.html', context)

def logout_acc(request):
    logout(request)
    return redirect('login_acc')


@login_required(login_url='login_acc')
def job_list(request):
    jobs = request.user.customer.job_set.all()

    myFilter = OrderFilter(request.GET, queryset=jobs)
    jobs = myFilter.qs   # filtered jobs

    context = {
        'jobs': jobs,
        'myFilter': myFilter,
    }
    return render(request, 'tracker/job_list.html', context)

@login_required(login_url='login_acc')
def add_job(request):
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)   # don't save yet
            job.customer = request.user.customer  # attach logged-in user
            job.save()  # now save with correct customer
            return redirect('job_list')
    else:
        form = JobForm()
    return render(request, 'tracker/add_job.html', {'form' : form})

@login_required(login_url='login_acc')
def edit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, customer=request.user.customer)
    if request.method == "POST":
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            return redirect('job_list')
    else:
        form = JobForm(instance=job)
    return render(request, 'tracker/edit_job.html', {'form':form})

@login_required(login_url='login_acc')
def delete_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, customer=request.user.customer)
    if request.method == "POST":
        job.delete()
        return redirect('job_list')
    return render(request, 'tracker/delete_job.html', {'job':job})