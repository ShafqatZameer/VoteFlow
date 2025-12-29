from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db.models import Count
from .models import ElectionCategory, Candidate, Vote
from .forms import CandidateForm


@staff_member_required
def admin_dashboard(request):
    """Admin dashboard overview"""
    total_candidates = Candidate.objects.count()
    total_votes = Vote.objects.count()
    total_categories = ElectionCategory.objects.count()
    
    context = {
        'total_candidates': total_candidates,
        'total_votes': total_votes,
        'total_categories': total_categories,
    }
    return render(request, 'voting/admin/dashboard.html', context)


@staff_member_required
def admin_candidates(request):
    """Manage candidates - list and add"""
    if request.method == 'POST':
        form = CandidateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Candidate added successfully!')
            return redirect('voting:admin_candidates')
    else:
        form = CandidateForm()
    
    candidates = Candidate.objects.all().select_related('category').order_by('category', 'order')
    categories = ElectionCategory.objects.all()
    
    context = {
        'form': form,
        'candidates': candidates,
        'categories': categories,
    }
    return render(request, 'voting/admin/candidates.html', context)


@staff_member_required
def admin_candidate_edit(request, candidate_id):
    """Edit a candidate"""
    candidate = get_object_or_404(Candidate, id=candidate_id)
    
    if request.method == 'POST':
        form = CandidateForm(request.POST, request.FILES, instance=candidate)
        if form.is_valid():
            form.save()
            messages.success(request, 'Candidate updated successfully!')
            return redirect('voting:admin_candidates')
    else:
        form = CandidateForm(instance=candidate)
    
    context = {
        'form': form,
        'candidate': candidate,
        'editing': True,
    }
    return render(request, 'voting/admin/candidate_edit.html', context)


@staff_member_required
def admin_candidate_delete(request, candidate_id):
    """Delete a candidate"""
    candidate = get_object_or_404(Candidate, id=candidate_id)
    
    if request.method == 'POST':
        candidate.delete()
        messages.success(request, 'Candidate deleted successfully!')
        return redirect('voting:admin_candidates')
    
    context = {
        'candidate': candidate,
    }
    return render(request, 'voting/admin/candidate_delete.html', context)


@staff_member_required
def admin_results(request):
    """View all votes cast"""
    votes = Vote.objects.all().select_related('user', 'candidate', 'category').order_by('-voted_at')
    
    context = {
        'votes': votes,
    }
    return render(request, 'voting/admin/results.html', context)


@staff_member_required
def admin_vote_summary(request):
    """View total votes per candidate"""
    # Get vote counts for each candidate
    candidates = Candidate.objects.annotate(
        vote_count=Count('votes_received')
    ).select_related('category').order_by('category', '-vote_count')
    
    # Calculate total votes
    total_votes = Vote.objects.count()
    
    # Group candidates by category
    categories_data = {}
    for candidate in candidates:
        category_name = candidate.category.name
        if category_name not in categories_data:
            categories_data[category_name] = []
        
        # Calculate percentage
        percentage = (candidate.vote_count / total_votes * 100) if total_votes > 0 else 0
        
        categories_data[category_name].append({
            'candidate': candidate,
            'vote_count': candidate.vote_count,
            'percentage': round(percentage, 2)
        })
    
    context = {
        'categories_data': categories_data,
        'total_votes': total_votes,
    }
    return render(request, 'voting/admin/vote_summary.html', context)
