from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Movie

def login_view(request):
    return render(request, 'login.html')

@login_required
def dashboard(request):
    movies = Movie.objects.all()
    return render(request, 'dashboard.html', {'movies': movies})

@login_required
def produce(request, id):
    movie = get_object_or_404(Movie, id=id)
    message = None
    if request.method == "POST":
        amount = int(request.POST['amount'])
        movie.raised += amount
        movie.save()
        message = f"You just produced ₹{amount:,} for {movie.title}!"
    return render(request, 'produce.html', {'movie': movie, 'message': message})