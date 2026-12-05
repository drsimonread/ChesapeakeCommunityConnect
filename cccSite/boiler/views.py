from django.shortcuts import render
from . import models

# Create your views here.
def about(request):
    return render(request, "boiler/about.html")

def help(request):
    if request.method == "POST":
        form = models.MessageForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "boiler/thxcontact.html")
    else:
        form=models.MessageForm()
    return render(request, "boiler/help.html", {'form' : form})

def contact(request):
    if request.method == "POST":
        form = models.MessageForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "boiler/thxcontact.html")
    else:
        form=models.MessageForm()
    return render(request, "boiler/help.html", {'form' : form})

def privacy_notice(request):
    return render(request, "boiler/privacy_notice.html")


def cookie_notice(request):
    return render(request, "boiler/cookie_notice.html")

def accessibility_statement(request):
    return render(request, "boiler/accessibility_statement.html")