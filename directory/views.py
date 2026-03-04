from django.shortcuts import render, get_object_or_404, redirect
from .models import Business, Category
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm, BusinessForm, ReviewForm
from django.db.models import Avg
from django.contrib import messages

# Create your views here.
def home(request):
    businesses = Business.objects.all().order_by('-created_at')[:6]
    categories = Category.objects.all()
    return render(request, 'home.html', {'businesses': businesses, 'categories': categories})

def business_list(request):
    businesses = Business.objects.all()
    return render(request, 'business_list.html', {'businesses': businesses})

def business_detail(request, pk):
    business = get_object_or_404(Business, pk=pk)
    return render(request, 'business_detail.html', {'business': business})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})

@login_required
def add_business(request):
    if request.method == 'POST':
        form = BusinessForm(request.POST, request.FILES)
        if form.is_valid():
            business = form.save(commit=False)
            business.owner = request.user
            business.save()
            return redirect('home')
    else:
        form = BusinessForm()

    return render(request, 'add_business.html', {'form': form})

def business_detail(request, pk):
    business = get_object_or_404(Business, pk=pk)
    reviews = business.review_set.all()
    average_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.business = business
            review.user = request.user
            review.save()
            return redirect('business_detail', pk=business.pk)
    else:
        form = ReviewForm()

    return render(request, 'business_detail.html', {
        'business': business,
        'reviews': reviews,
        'form': form,
        'average_rating': average_rating
    })

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('home')