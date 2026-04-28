from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def startup_dashboard_view(request):
    username = request.user.username
    try:
        from businesses.models import PitchRequest, Meeting
        from feedback.models import Feedback
        from accounts.models import StartupProfile

        all_pitches       = PitchRequest.objects(startup_username=username)
        total_pitches     = all_pitches.count()
        accepted          = all_pitches.filter(status='accepted').count()
        pending           = all_pitches.filter(status='pending').count()
        rejected          = all_pitches.filter(status='rejected').count()
        acceptance_rate   = round((accepted / total_pitches * 100), 1) if total_pitches > 0 else 0
        recent_pitches    = list(all_pitches.order_by('-created_at')[:5])
        upcoming_meetings = list(Meeting.objects(startup_username=username, status='upcoming').order_by('meeting_date')[:3])
        all_feedback      = Feedback.objects(startup_username=username)
        recent_feedback   = list(all_feedback.order_by('-created_at')[:3])
        avg_rating        = 0
        if all_feedback.count() > 0:
            ratings    = [f.rating for f in all_feedback if f.rating]
            avg_rating = round(sum(ratings) / len(ratings), 1) if ratings else 0
        highly_positive = all_feedback.filter(category='Highly Positive').count()
        positive        = all_feedback.filter(category='Positive').count()
        neutral         = all_feedback.filter(category='Neutral').count()
        negative        = all_feedback.filter(category='Negative').count()
        try:
            profile = StartupProfile.objects.get(username=username)
        except:
            profile = None
    except Exception as e:
        print(f"Startup dashboard error: {e}")
        total_pitches = accepted = pending = rejected = 0
        acceptance_rate = avg_rating = 0
        highly_positive = positive = neutral = negative = 0
        recent_pitches = upcoming_meetings = recent_feedback = []
        profile = None

    context = {
        'user': request.user, 'profile': profile,
        'total_pitches': total_pitches, 'accepted': accepted,
        'pending': pending, 'rejected': rejected,
        'acceptance_rate': acceptance_rate, 'recent_pitches': recent_pitches,
        'upcoming_meetings': upcoming_meetings, 'recent_feedback': recent_feedback,
        'avg_rating': avg_rating, 'highly_positive': highly_positive,
        'positive': positive, 'neutral': neutral, 'negative': negative,
    }
    return render(request, 'dashboard/startup_dashboard.html', context)


@login_required
def all_pitches_view(request):
    username = request.user.username
    try:
        from businesses.models import PitchRequest
        status = request.GET.get('status', '')
        all_pitches = PitchRequest.objects(startup_username=username)
        if status:
            all_pitches = all_pitches.filter(status=status)
        all_pitches = list(all_pitches.order_by('-created_at'))
    except Exception as e:
        print(f"All pitches error: {e}")
        all_pitches = []
    context = {
        'user': request.user,
        'pitches': all_pitches,
        'selected_status': status,
    }
    return render(request, 'dashboard/all_pitches.html', context)


@login_required
def all_meetings_startup_view(request):
    username = request.user.username
    try:
        from businesses.models import Meeting
        status = request.GET.get('status', '')
        all_meetings = Meeting.objects(startup_username=username)
        if status:
            all_meetings = all_meetings.filter(status=status)
        all_meetings = list(all_meetings.order_by('-created_at'))
    except Exception as e:
        print(f"All meetings error: {e}")
        all_meetings = []
    context = {
        'user': request.user,
        'meetings': all_meetings,
        'selected_status': status,
    }
    return render(request, 'dashboard/all_meetings_startup.html', context)


@login_required
def all_feedback_startup_view(request):
    username = request.user.username
    try:
        from feedback.models import Feedback
        category = request.GET.get('category', '')
        all_feedback = Feedback.objects(startup_username=username)
        if category:
            all_feedback = all_feedback.filter(category=category)
        all_feedback = list(all_feedback.order_by('-created_at'))
    except Exception as e:
        print(f"All feedback error: {e}")
        all_feedback = []
    context = {
        'user': request.user,
        'feedbacks': all_feedback,
        'selected_category': category,
    }
    return render(request, 'dashboard/all_feedback_startup.html', context)


@login_required
def business_dashboard_view(request):
    username = request.user.username
    try:
        from businesses.models import PitchRequest, Meeting
        from feedback.models import Feedback
        from accounts.models import BusinessProfile

        all_requests      = PitchRequest.objects(business_username=username)
        total_requests    = all_requests.count()
        accepted          = all_requests.filter(status='accepted').count()
        rejected          = all_requests.filter(status='rejected').count()
        pending           = all_requests.filter(status='pending').count()
        feedback_given    = Feedback.objects(business_username=username).count()
        incoming_pitches  = list(all_requests.filter(status='pending').order_by('-created_at')[:5])
        upcoming_meetings = list(Meeting.objects(business_username=username, status='upcoming').order_by('meeting_date')[:3])
        recent_feedback   = list(Feedback.objects(business_username=username).order_by('-created_at')[:3])
        try:
            profile = BusinessProfile.objects.get(username=username)
        except:
            profile = None
    except Exception as e:
        print(f"Business dashboard error: {e}")
        total_requests = accepted = rejected = pending = feedback_given = 0
        incoming_pitches = upcoming_meetings = recent_feedback = []
        profile = None

    context = {
        'user': request.user, 'profile': profile,
        'total_requests': total_requests, 'accepted': accepted,
        'rejected': rejected, 'pending': pending,
        'feedback_given': feedback_given, 'incoming_pitches': incoming_pitches,
        'upcoming_meetings': upcoming_meetings, 'recent_feedback': recent_feedback,
    }
    return render(request, 'dashboard/business_dashboard.html', context)


@login_required
def all_requests_view(request):
    username = request.user.username
    try:
        from businesses.models import PitchRequest
        status = request.GET.get('status', '')
        all_requests = PitchRequest.objects(business_username=username)
        if status:
            all_requests = all_requests.filter(status=status)
        all_requests = list(all_requests.order_by('-created_at'))
    except Exception as e:
        print(f"All requests error: {e}")
        all_requests = []
    context = {
        'user': request.user,
        'requests': all_requests,
        'selected_status': status,
    }
    return render(request, 'dashboard/all_requests.html', context)


@login_required
def all_meetings_business_view(request):
    username = request.user.username
    try:
        from businesses.models import Meeting
        status = request.GET.get('status', '')
        all_meetings = Meeting.objects(business_username=username)
        if status:
            all_meetings = all_meetings.filter(status=status)
        all_meetings = list(all_meetings.order_by('-created_at'))
    except Exception as e:
        print(f"All meetings error: {e}")
        all_meetings = []
    context = {
        'user': request.user,
        'meetings': all_meetings,
        'selected_status': status,
    }
    return render(request, 'dashboard/all_meetings_business.html', context)


@login_required
def all_feedback_business_view(request):
    username = request.user.username
    try:
        from feedback.models import Feedback
        category = request.GET.get('category', '')
        all_feedback = Feedback.objects(business_username=username)
        if category:
            all_feedback = all_feedback.filter(category=category)
        all_feedback = list(all_feedback.order_by('-created_at'))
    except Exception as e:
        print(f"All feedback error: {e}")
        all_feedback = []
    context = {
        'user': request.user,
        'feedbacks': all_feedback,
        'selected_category': category,
    }
    return render(request, 'dashboard/all_feedback_business.html', context)