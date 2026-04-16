from django.shortcuts import render,redirect
from django.contrib import messages

# Create your views here.
def landing(request):
    return render(request,'landing.html')

def msg_render(request):
    messages.success(request,'successfull done')
    messages.error(request,'Error 404')
    messages.info(request,'welcome to dashboard')
    messages.warning(request,'ceredential required')
    return render(request,'landing.html')

def msg_redirect(request):
    messages.success(request,'successfull done')
    return redirect('landing')
