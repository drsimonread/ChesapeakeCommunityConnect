from functools import wraps

from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponse, HttpResponseBadRequest
from django.urls import reverse
from boiler.models import Message
from account.models import Member
from .models import CommentReport, CommentReport, PostReport, UserReport
from mapViewer.models import MapPost, PostComment, PostComment
from .forms import MemberManager, TagAdder, TagRemover
from django.db.models import Count


def _has_moderation_access(request):
    member_id = request.session.get("user")
    try:
        member_id = int(member_id)
    except (TypeError, ValueError):
        return False
    return Member.objects.filter(
        pk=member_id,
        ranking__in=(98, 99),
    ).exists()



def moderation_required(*allowed_ranks):
    def decorator(view):
        @wraps(view)
        def wrapped(request, *args, **kwargs):
            rank = Member.objects.filter(pk=request.session.get("user")).values_list(
                "ranking", flat=True
            ).first()
            if rank not in allowed_ranks:
                return redirect("mapViewer:default")
            request.moderation_rank = rank
            return view(request, *args, **kwargs)

        return wrapped

    return decorator


@moderation_required(98, 99)
def default(request):
    return render(request, "Janitor/dashboard.html", {
        "pending_count": MapPost.objects.filter(visibility=0).count(),
        "report_count": (
            PostReport.objects.count() + CommentReport.objects.count() + UserReport.objects.count()
        ),
    })

@moderation_required(98, 99)
def contactList(request):
    messages = Message.objects.all()
    return render(request, "Janitor/contactList.html", {'messages' : messages,})

@moderation_required(99)
def memberList(request):
    members = Member.objects.exclude(pk=request.session.get('user',-1))
    memberStats = []
    for user in members:
        visibleposts = MapPost.objects.filter(author=user, visibility=1).count()
        reports = PostReport.objects.filter(post__author=user).count()+UserReport.objects.filter(account=user).count()
        memberStats.append({'user' : user, 'goodposts': visibleposts, 'reports':reports})
    
    return render(request, "Janitor/memberList.html", {'members' : memberStats,})

@moderation_required(99)
def member_manage(request, want):
    if Member.objects.filter(pk=want).exists():
        userInz=Member.objects.get(pk=want)
    else:
        return redirect(memberList)
    if request.method == 'POST':
        form = MemberManager(request.POST, request.FILES, instance=userInz)
        if form.is_valid():
            form.save()
    else:
        form = MemberManager(instance=userInz)
    return render(request, 'Janitor/memberManager.html', {'form' : form,
                                                          })

@moderation_required(98, 99)
def pendingPostList(request):
    if request.method == "POST":
        post = get_object_or_404(
            MapPost,
            pk=request.POST.get("pk"),
            visibility=0,
        )
        action = request.POST.get("action")
        if action not in {"approve", "reject"}:
            return HttpResponseBadRequest("Choose whether to approve or reject the post.")

        post.visibility = 1 if action == "approve" else -1
        post.save(update_fields=["visibility"])
        return redirect(f"{reverse('Janitor:pending_posts')}?updated={action}")

    status_messages = {
        "approve": "Post approved and published.",
        "reject": "Post rejected.",
    }
    return render(request, "Janitor/pendingPostList.html", {
        "pending_posts": MapPost.objects.filter(
            visibility=0
        ).select_related("author").order_by("created"),
        "status_message": status_messages.get(request.GET.get("updated")),
    })

@moderation_required(98, 99)
def tagList(request):
    msg = ""
    addForm = TagAdder()
    delForm = TagRemover()
    if request.method == "POST":
        if 'addTag' in request.POST:
            addForm = TagAdder(request.POST)
            if addForm.is_valid():
                addForm.save()
                msg = addForm.cleaned_data['name'] + " has been successfully added."
                addForm = TagAdder()
        elif 'delTag' in request.POST:
            delForm = TagRemover(request.POST)
            if delForm.is_valid():
                for tag in delForm.cleaned_data['tags']:
                    tag.delete()
                msg = "Tag(s) successfully deleted."
    return render(request, "Janitor/tagList.html", {
        'msg' : msg,
        'addForm' : addForm,
        'delForm' : delForm,
    })

def exportData(request):
    #https://docs.djangoproject.com/en/5.0/howto/outputting-csv/
    return HttpResponse("Not implemented yet")

@moderation_required(98, 99)
def reportList(request):
    if not _has_moderation_access(request):
        return redirect(reverse("mapViewer:default"))

    msg=""
    if request.method == "POST":
        if request.POST.get('type') == 'user':
            userInz = Member.objects.get(pk=request.POST.get('pk'))
            msg=userInz.name + "'s reports have been cleared."
            UserReport.objects.filter(account=userInz).delete()
        elif request.POST.get('type') == 'comment':
            commentInz = PostComment.objects.get(pk=request.POST.get('pk'))
            msg="Comment reports have been cleared."
            CommentReport.objects.filter(comment=commentInz).delete()
        else:
            postInz = MapPost.objects.get(pk=request.POST.get('pk'))
            msg=postInz.title + "'s reports have been cleared."
            PostReport.objects.filter(post=postInz).delete()
    pwReports = MapPost.objects.filter(postreport__id__gt=0).distinct().annotate(num_reports=Count("postreport")).order_by('-num_reports')
    cwReports = PostComment.objects.filter(commentreport__id__gt=0).distinct().annotate(num_reports=Count("commentreport")).order_by('-num_reports')
    uwReports = Member.objects.filter(userreport__id__gt=0).distinct().annotate(num_reports=Count("userreport")).order_by('-num_reports')
    pList = []
    cList = []
    uList = []
    for item in pwReports:
        reports = PostReport.objects.filter(post=item)
        tempList = [item,reports]
        pList.append(tempList)
    for item in cwReports:
        reports = CommentReport.objects.filter(comment=item)
        tempList = [item,reports]
        cList.append(tempList)
    for item in uwReports:
        reports = UserReport.objects.filter(account=item)
        tempList = [item,reports]
        uList.append(tempList)
    return render(request, 'Janitor/reportList.html', {
        'msg' : msg,
        'pList' : pList,
        'cList' : cList,
        'uList' : uList,
    })


def commentList(request):
    if not _has_moderation_access(request):
        return redirect(reverse("mapViewer:default"))

    if request.method == "POST":
        if request.POST.get("action") != "delete_comment":
            return HttpResponseBadRequest("Choose a valid comment action.")
        try:
            comment_id = int(request.POST.get("comment", ""))
        except (TypeError, ValueError):
            return HttpResponseBadRequest("Choose a valid comment.")
        comment = get_object_or_404(PostComment, pk=comment_id)
        comment.replies.update(parent=comment.parent)
        comment.delete()
        return redirect(f"{reverse('Janitor:comment_list')}?deleted=1")

    comments = (
        PostComment.objects.select_related("author", "post", "parent")
        .prefetch_related("commentreport_set")
        .order_by("-created")
    )
    return render(request, "Janitor/commentList.html", {
        "comments": comments,
        "deleted": request.GET.get("deleted") == "1",
    })

