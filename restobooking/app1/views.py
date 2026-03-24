from django.shortcuts import render, redirect, get_object_or_404
from .models import Restaurant,Reservation,Table
from .forms import ReservationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth import logout
from django.contrib.auth.models import User

def home(request):
    restaurants = Restaurant.objects.all()
    return render(request,'home.html',{'restaurants':restaurants})


def restaurants(request):
    restaurants = Restaurant.objects.all()
    return render(request,'restaurants.html',{'restaurants':restaurants})

def restaurant_detail(request, id):
    restaurant = get_object_or_404(Restaurant, id=id)
    return render(request, 'restaurant_detail.html', {'restaurant': restaurant})

def menu(request, id):
    restaurant = get_object_or_404 (Restaurant,id=id)
    return render (request, 'menu.html', {'restaurant':restaurant})


@login_required
def reserve_table(request, id):
    restaurant = get_object_or_404(Restaurant, id=id)

    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.restaurant = restaurant
            booking.user = request.user   

       
        booking.save()
        return redirect('my_bookings')
    else:
        form = ReservationForm()

    return render(request, 'reserve_table.html', {
        'form': form,
        'restaurant': restaurant
    })

@login_required
def my_bookings(request):
    bookings = Reservation.objects.filter(user=request.user)
    return render(request, 'my_bookings.html', {'bookings': bookings})


def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, 'register.html')

def contact(request):
    return render(request, 'contact.html')


def logout_view(request):
    logout(request)
    return redirect('home')