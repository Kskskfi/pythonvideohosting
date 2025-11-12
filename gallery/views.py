from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Video, Like, Comment
from .forms import VideoForm

def home(request):
    if request.user.is_authenticated:
        videos = Video.objects.all().order_by('-uploaded_at')
        return render(request, 'home.html', {'videos': videos})
    else:
        return render(request, 'home.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return render(request, 'home.html')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return render(request, 'home.html')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

@login_required
def user_logout(request):
    from django.contrib.auth import logout
    logout(request)
    return render(request, 'home.html')

@login_required
def account(request):
    videos = Video.objects.filter(user=request.user)
    return render(request, 'account.html', {'videos': videos})

@login_required
def upload_video(request):
    if request.method == 'POST':
        form = VideoForm(request.POST, request.FILES)
        if form.is_valid():
            video = form.save(commit=False)
            video.user = request.user
            video.save()
            return redirect('home')
    else:
        form = VideoForm()
    return render(request, 'upload_video.html', {'form': form})

@csrf_exempt
@login_required
def like_video(request, video_id):
    if request.method == 'POST':
        video = get_object_or_404(Video, id=video_id)
        like, created = Like.objects.get_or_create(user=request.user, video=video)
        if not created:
            like.delete()
            return JsonResponse({'success': True, 'message': 'Лайк/дизлайк удален'})
        return JsonResponse({'success': True, 'message': 'Лайк/дизлайк поставлен'})
    return JsonResponse({'success': False, 'message': 'Недопустимый метод запроса'})

@csrf_exempt
@login_required
def add_comment(request, video_id):
    if request.method == 'POST':
        video = get_object_or_404(Video, id=video_id)
        text = request.POST.get('text')
        if text:
            Comment.objects.create(video=video, user=request.user, text=text)
            return JsonResponse({'success': True, 'message': 'Комментарий добавлен'})
        return JsonResponse({'success': False, 'message': 'Текст комментария отсутствует'})
    return JsonResponse({'success': False, 'message': 'Недопустимый метод запроса'})

@login_required
def filter_videos(request):
    videos = Video.objects.all().order_by('title')
    return render(request, 'home.html', {'videos': videos})
