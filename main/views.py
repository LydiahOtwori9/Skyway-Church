from django.shortcuts import render

def home(request):
    return render(request, "home.html")
def about(request):
    return render(request, "about.html")
def events(request):
    return render(request, "events.html")
def giving(request):
    return render(request, "giving.html")