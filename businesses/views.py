from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import datetime
from accounts.models import BusinessProfile, StartupProfile
from .models import PitchRequest, Meeting


@login_required
def browse_businesses_view(request):
    search       = request.GET.get('search', '').strip()
    industry     = request.GET.get('industry', '').strip()
    biz_type     = request.GET.get('business_type', '').strip()
    availability = request.GET.get('availability', '').strip()
    biz_size     = request.GET.get('business_size', '').strip()

    # ✅ Start with all businesses from MongoDB
    businesses = BusinessProfile.objects.all()

    if search:
        businesses = businesses.filter(
            __raw__={'$or': [
                {'business_name': {'$regex': search, '$options': 'i'}},
                {'location':      {'$regex': search, '$options': 'i'}},
            ]}
        )

    if industry:
        businesses = businesses.filter(industry=industry)

    if biz_type:
        businesses = businesses.filter(business_type=biz_type)

    if availability:
        businesses = businesses.filter(availability=availability)

    if biz_size:
        businesses = businesses.filter(business_size=biz_size)

    context = {
        'businesses':           list(businesses),   # ✅ evaluate queryset once
        'total':                businesses.count(),
        'search':               search,
        'selected_industry':    industry,
        'selected_type':        biz_type,
        'selected_availability': availability,
        'selected_size':        biz_size,
    }

    return render(request, 'businesses/browse.html', context)


@login_required
def send_pitch_view(request, business_username):
    # ✅ Only startups can send pitches
    if request.user.user_type != 'startup':
        messages.error(request, 'Only startup owners can send pitches.')
        return redirect('dashboard')

    try:
        business = BusinessProfile.objects.get(username=business_username)
    except BusinessProfile.DoesNotExist:
        messages.error(request, 'Business not found!')
        return redirect('browse_businesses')

    try:
        startup = StartupProfile.objects.get(username=request.user.username)
    except StartupProfile.DoesNotExist:
        startup = None

    if request.method == 'POST':
        # ✅ Prevent duplicate pending pitches to the same business
        existing = PitchRequest.objects(
            startup_username=request.user.username,
            business_username=business_username,
            status='pending'
        ).first()

        if existing:
            messages.error(request, 'You already have a pending pitch to this business!')
            return redirect('send_pitch', business_username=business_username)

        product_name        = request.POST.get('product_name', '').strip()
        product_description = request.POST.get('product_description', '').strip()
        purpose             = request.POST.get('purpose', '').strip()

        if not product_name or not product_description or not purpose:
            messages.error(request, 'Please fill all required fields.')
            return redirect('send_pitch', business_username=business_username)

        try:
            pitch = PitchRequest(
                startup_username    = request.user.username,
                startup_name        = startup.startup_name if startup and startup.startup_name else request.user.username,
                business_username   = business_username,
                business_name       = business.business_name,
                product_name        = product_name,
                product_description = product_description,
                purpose             = purpose,
                special_message     = request.POST.get('special_message', ''),
                status              = 'pending',
                created_at          = datetime.now(),
                updated_at          = datetime.now(),
            )
            pitch.save()
            messages.success(request, f'Pitch sent to {business.business_name} successfully!')
            return redirect('dashboard')

        except Exception as e:
            print(f"Error saving pitch: {e}")
            messages.error(request, f'Error sending pitch: {str(e)}')
            return redirect('send_pitch', business_username=business_username)

    context = {
        'business': business,
        'startup':  startup,
    }
    return render(request, 'businesses/send_pitch.html', context)


@login_required
def handle_pitch_view(request, pitch_id):
    # ✅ Only business owners can handle pitches
    if request.user.user_type != 'business':
        messages.error(request, 'Only business owners can accept or reject pitches.')
        return redirect('dashboard')

    if request.method != 'POST':
        return redirect('business_dashboard')

    action = request.POST.get('action')

    try:
        pitch = PitchRequest.objects.get(id=pitch_id)
    except Exception:
        messages.error(request, 'Pitch not found!')
        return redirect('business_dashboard')

    # ✅ Make sure this business owns this pitch
    if pitch.business_username != request.user.username:
        messages.error(request, 'You do not have permission to handle this pitch.')
        return redirect('business_dashboard')

    if action == 'accept':
        meeting_date     = request.POST.get('meeting_date', '')
        meeting_time     = request.POST.get('meeting_time', '')
        meeting_type     = request.POST.get('meeting_type', '')
        meeting_link     = request.POST.get('meeting_link', '')
        meeting_location = request.POST.get('meeting_location', '')

        if not meeting_date or not meeting_time:
            messages.error(request, 'Please provide a meeting date and time.')
            return redirect('business_dashboard')

        pitch.status        = 'accepted'
        pitch.preferred_date = meeting_date
        pitch.preferred_time = meeting_time
        pitch.meeting_type  = meeting_type
        pitch.updated_at    = datetime.now()
        pitch.save()

        Meeting(
            pitch_request_id  = str(pitch.id),
            startup_username  = pitch.startup_username,
            business_username = pitch.business_username,
            startup_name      = pitch.startup_name,
            business_name     = pitch.business_name,
            meeting_date      = meeting_date,
            meeting_time      = meeting_time,
            meeting_type      = meeting_type,
            meeting_link      = meeting_link,
            meeting_location  = meeting_location,
            status            = 'upcoming',
            created_at        = datetime.now(),
        ).save()

        messages.success(request, f'Pitch accepted! Meeting scheduled for {meeting_date} at {meeting_time}.')

    elif action == 'reject':
        pitch.status     = 'rejected'
        pitch.updated_at = datetime.now()
        pitch.save()
        messages.success(request, 'Pitch rejected successfully.')

    else:
        messages.error(request, 'Invalid action.')

    return redirect('business_dashboard')