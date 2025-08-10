from django.db import models
from django.db.models import Count
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import JsonResponse
from .forms import CustomUserCreationForm, PhotoUploadForm
from .models import Photo, Like

def home(request):
    
    trending_photos = Photo.objects.annotate(
        like_count=Count('like')
    ).order_by('-like_count')[:3]
    
    return render(request, 'gallery/home.html', {
        'trending_photos': trending_photos
    })

def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('welcome')
    else:
        form = CustomUserCreationForm()
    return render(request, 'gallery/signup.html', {'form': form})

@login_required
def welcome(request):
    return render(request, 'gallery/welcome.html', {'username': request.user.username})

@login_required
def photo_list(request):
   
    photos = Photo.objects.annotate(
        like_count=Count('like')
    ).order_by('-like_count', '-id')
    
    paginator = Paginator(photos, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    
    for photo in page_obj:
        photo.is_liked = photo.like_set.filter(user=request.user).exists()
    
    return render(request, 'gallery/photo_list.html', {
        'page_obj': page_obj
    })

@login_required
def upload_photo(request):
    if request.method == 'POST':
        form = PhotoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.user = request.user
            photo.save()
            return redirect('photo_list')
    else:
        form = PhotoUploadForm()
    return render(request, 'gallery/upload.html', {'form': form})

@login_required
def like_photo(request, photo_id):
    photo = get_object_or_404(Photo, id=photo_id)
    
    if request.method == 'POST':
        like, created = Like.objects.get_or_create(
            user=request.user,
            photo=photo
        )
        
        if not created:
            like.delete()
        
        # Return JSON response for AJAX requests
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'like_count': photo.like_set.count(),
                'is_liked': created
            })
    
    # Fallback for non-AJAX requests
    return redirect(request.META.get('HTTP_REFERER', 'photo_list'))