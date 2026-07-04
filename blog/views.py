from django.shortcuts import render

def home(request):
    return render(request,'blog/home.html')


def contact(request):
    return render(request,'blog/contact.html')

def new(request):
    return render(request,'blog/new.html')

def about(request):
    return render(request,'blog/about.html')

def main(request):
    return render(request,'blog/main.html')

