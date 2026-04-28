from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import datetime
from .models import Feedback
from businesses.models import Meeting, PitchRequest


def categorize_feedback(rating, interested):
    if interested and rating >= 4:
        return 'Highly Positive'
    elif interested and rating == 3:
        return 'Positive'
    elif interested and rating <= 2:
        return 'Neutral'
    elif not interested and rating >= 3:
        return 'Neutral'
    else:
        return 'Negative'


@login_required
def give_feedback_view(request, meeting_id):
    try:
        meeting = Meeting.objects.get(id=meeting_id)
    except:
        messages.error(request, 'Meeting not found!')
        return redirect('business_dashboard')

    # Get pitch request
    try:
        pitch = PitchRequest.objects.get(id=meeting.pitch_request_id)
    except:
        pitch = None

    if request.method == 'POST':
        interested        = request.POST.get('interested') == 'yes'
        rating            = int(request.POST.get('rating', 0))
        rejection_reason  = request.POST.get('rejection_reason', '')
        suggestions       = request.POST.get('suggestions', '')
        comments          = request.POST.get('comments', '')
        purpose_response  = request.POST.get('purpose_response', '')

        # Auto categorize
        category = categorize_feedback(rating, interested)

        try:
            feedback = Feedback(
                pitch_request_id  = str(meeting.pitch_request_id),
                startup_username  = meeting.startup_username,
                business_username = meeting.business_username,
                startup_name      = meeting.startup_name,
                business_name     = meeting.business_name,
                interested        = interested,
                rating            = rating,
                rejection_reason  = rejection_reason,
                suggestions       = suggestions,
                comments          = comments,
                purpose_response  = purpose_response,
                category          = category,
                created_at        = datetime.now(),
            )
            feedback.save()

            # Update meeting status to completed
            meeting.status = 'completed'
            meeting.save()

            print(f"Feedback saved! Category: {category}")
            messages.success(request, 'Feedback submitted successfully!')
            return redirect('business_dashboard')

        except Exception as e:
            print(f"Error saving feedback: {e}")
            messages.error(request, f'Error submitting feedback: {e}')

    context = {
        'user':    request.user,
        'meeting': meeting,
        'pitch':   pitch,
    }
    return render(request, 'feedback/feedback_form.html', context)