from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import ReportForm
from .models import Report

@login_required
def report_user(request, user_id):
    reported_user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.reported_user = reported_user
            report.reported_by = request.user
            report.save()
            return redirect('account:profile', user_id=reported_user.id)
    else:
        form = ReportForm()

    return render(request, 'account/report_user.html', {'form': form, 'reported_user': reported_user})