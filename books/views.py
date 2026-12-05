from django.shortcuts import render,redirect
from django.contrib.auth import login,authenticate,logout
from .forms import SignupForm,LoginForm
from .models import Book
from django.contrib.auth.decorators import login_required
from django.utils.http import url_has_allowed_host_and_scheme


def home(request):

    books = Book.objects.all()

    context = {
        'books': books
    }

    return render(request, 'home.html', context)

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)  

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request,username=username,password=password)

            if user is not None:
                login(request,user)
                next_url = request.POST.get('next') or request.GET.get('next')
                if next_url and url_has_allowed_host_and_scheme(
                    next_url,
                    allowed_hosts={request.get_host()}
                ):
                     return redirect(next_url)

                return redirect('home')

            else:
                form.add_error(None,"Invalid username of password")

    else:
            form = LoginForm()

    return render(request,'login.html',{
        'form':form
    })        


def signup_view(request):
    if request.method == 'POST':
      form = SignupForm(request.POST)

      if form.is_valid():
         user = form.save()
         login(request,user)
         return redirect('home')

    else:
         form = SignupForm()   

    return render(request,'signup.html',{
        'form':form
    })


def logout_view(request):

    logout(request)

    return redirect('home')


@login_required
def my_account(request):
    return render(request, 'account.html')
