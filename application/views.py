from django.shortcuts import render

# Create your views here.
def hello(req):
    return render(req, "application/hello.html")

def about(req):
    return render(req, "application/about.html")
