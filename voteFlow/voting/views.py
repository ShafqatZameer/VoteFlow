from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.conf import settings
from datetime import timedelta
from .models import ElectionCategory, Candidate, Vote, Ballot

# Create your views here.

@login_required
def ballot(request):
    """Display voting ballot"""
    # Check if user has already voted
    user_ballot = Ballot.objects.filter(user=request.user, is_complete=True).first()
    if user_ballot:
        # Check cooldown period
        cooldown_minutes = settings.VOTE_COOLDOWN_MINUTES
        if cooldown_minutes > 0:
            time_since_vote = timezone.now() - user_ballot.submitted_at
            cooldown_period = timedelta(minutes=cooldown_minutes)
            
            if time_since_vote < cooldown_period:
                remaining_time = cooldown_period - time_since_vote
                minutes_left = int(remaining_time.total_seconds() / 60)
                seconds_left = int(remaining_time.total_seconds() % 60)
                messages.warning(request, f'You can vote again in {minutes_left} minute(s) and {seconds_left} second(s).')
                return redirect('voting:thank_you')
            else:
                # Reset ballot for new vote
                user_ballot.is_complete = False
                user_ballot.save()
                Vote.objects.filter(user=request.user).delete()
        else:
            messages.info(request, 'You have already submitted your vote.')
            return redirect('voting:thank_you')
    
    # Get all active categories and candidates
    categories = ElectionCategory.objects.filter(is_active=True).prefetch_related('candidates')
    
    if request.method == 'POST':
        # Process vote submission
        votes_data = []
        for category in categories:
            candidate_id = request.POST.get(f'category_{category.id}')
            if candidate_id:
                try:
                    candidate = Candidate.objects.get(id=candidate_id, category=category, is_active=True)
                    votes_data.append({
                        'category': category,
                        'candidate': candidate
                    })
                except Candidate.DoesNotExist:
                    messages.error(request, f'Invalid candidate selected for {category.name}')
                    return render(request, 'voting/ballot.html', {'categories': categories})
        
        # Save all votes
        for vote_data in votes_data:
            Vote.objects.update_or_create(
                user=request.user,
                category=vote_data['category'],
                defaults={'candidate': vote_data['candidate']}
            )
        
        # Mark ballot as complete
        Ballot.objects.update_or_create(
            user=request.user,
            defaults={'is_complete': True, 'submitted_at': timezone.now()}
        )
        
        messages.success(request, 'Your vote has been successfully submitted!')
        return redirect('voting:thank_you')
    
    return render(request, 'voting/ballot.html', {'categories': categories})


@login_required
def thank_you(request):
    """Thank you page after voting"""
    ballot = Ballot.objects.filter(user=request.user, is_complete=True).first()
    return render(request, 'voting/thank_you.html', {'ballot': ballot})
