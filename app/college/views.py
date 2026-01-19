from django.shortcuts import render, redirect, get_object_or_404
from .models import Colleges, SavedProfile
from django.contrib.auth.decorators import login_required


@login_required
def college_list(request):
    colleges = Colleges.objects.all()   # <-- changed variable name

    query = request.GET.get('q')
    course = request.GET.get('COURSE')
    city = request.GET.get('CITY')
    rating = request.GET.get('RATING')
    sort = request.GET.get('sort')
    marks = request.GET.get('marks')

    if query:
        colleges = colleges.filter(NAME__icontains=query)
    
    if course:
        colleges = colleges.filter(COURSE=course)

    if city:
        colleges = colleges.filter(CITY=city)
    
    if rating:
        colleges = colleges.filter(RATING=rating)

    if marks:
        try:
            marks_value = int(marks)
            colleges = colleges.filter(MARKS__lte=marks_value)
        except ValueError:
            pass  

    # Sorting
    if sort == 'FEES_DESC':
        colleges = colleges.order_by('-FEES')
    elif sort == 'FEES_ASC':
        colleges = colleges.order_by('FEES')
    elif sort == 'RATING_DESC':
        colleges = colleges.order_by('-RATING')
    elif sort == 'RATING_ASC':
        colleges = colleges.order_by('RATING')
    elif sort == 'MARKS_DESC':
        colleges = colleges.order_by('-MARKS')
    elif sort == 'MARKS_ASC':
        colleges = colleges.order_by('MARKS')

    # Saved college ids for this user
    saved_college_ids = SavedProfile.objects.filter(user=request.user).values_list('college_id', flat=True)

    context = {
        'colleges': colleges,   # <-- updated key
        'city_choice': Colleges.CITY_CHOICE,
        'course_choice': Colleges.COURSE_CHOICE,
        'rating_choice': Colleges.RATING_CHOICE,
        'saved_college_ids': saved_college_ids,
    }

    return render(request, 'college.html', context)



@login_required
def profile_view(request):
    saved_college = SavedProfile.objects.filter(user=request.user)
    return render(request, 'profile.html', {
        'user': request.user,
        'saved_college': saved_college
    })


@login_required
def saved_view(request, college_id):
    college = get_object_or_404(Colleges, id=college_id)
    SavedProfile.objects.get_or_create(user=request.user, college=college)
    return redirect('college_list')


@login_required
def remove_view(request, college_id):
    college = get_object_or_404(Colleges, id=college_id)
    SavedProfile.objects.filter(user=request.user, college=college).delete()
    return redirect('profile')
