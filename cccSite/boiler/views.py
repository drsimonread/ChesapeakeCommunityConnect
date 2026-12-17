from django.shortcuts import render
from . import models
from cccSite import spam_protection

# Create your views here.
def about(request):
    return render(request, "boiler/about.html")

def help(request):
    return _contact_form(request)

def contact(request):
    return _contact_form(request)

# the Contact Us form, on both the help and contact pages. refuses bots and too many messages (issue #116)
def _contact_form(request):
    status = 200
    if request.method == "POST":
        form = models.MessageForm(request.POST)
        spam_error = spam_protection.check_form(request, "contact")
        if spam_error:
            form.add_error(None, spam_error)
            status = 429
        elif form.is_valid():
            form.save()
            return render(request, "boiler/thxcontact.html")
    else:
        form=models.MessageForm()
    return render(request, "boiler/help.html", {'form' : form}, status=status)

def privacy_notice(request):
    return render(request, "boiler/privacy_notice.html")

def cookie_notice(request):
    return render(request, "boiler/cookie_notice.html")

def accessibility_statement(request):
    return render(request, "boiler/accessibility_statement.html")