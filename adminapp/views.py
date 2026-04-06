import requests
import pytz
import datetime

from django.shortcuts import render, redirect
from django.contrib.auth.hashers import make_password, check_password

from .forms import UserForm
from .models import useraccount   # ✅ IMPORT MODEL


def adminapphomepage(request):
    return render(request, 'adminapp/projecthomepage.html')


def printer(request):
    if request.method == "POST":
        user_input = request.POST.get('klu')
        return render(request, 'adminapp/printer.html', {'klu': user_input})

    return render(request, 'adminapp/printer.html')


def timetable(request):
    return render(request, 'adminapp/timetable.html')


def time1(request):
    if request.method == "POST":
        klu = request.POST.get('klu')
        time1 = pytz.timezone(klu)
        print("current time is : ", datetime.datetime.now(time1))

    return render(request, 'adminapp/time1.html')


# ✅ SIGNUP (FIXED)
def signup(request):
    if request.method == 'POST':
        form = UserForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data.get('password'))
            user.save()

            return redirect('adminapphomepage')

    else:
        form = UserForm()

    return render(request, 'adminapp/signup.html', {'form': form})



def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = useraccount.objects.get(email=email)

            if check_password(password, user.password):
                request.session["user_email"] = user.email
                request.session["user_name"] = user.firstname

                return redirect('adminapphomepage')
            else:
                error = "Invalid Credentials"

        except useraccount.DoesNotExist:
            error = "User not found"

        return render(request, 'adminapp/login.html', {'error': error})

    return render(request, 'adminapp/login.html')


def weather1(request):
    weather_data = {}
    error_message = ""

    if request.method == "POST":
        city = request.POST.get('city')
        api_key = "2384699644b2726b8c60e5dd9b03ddc7"

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url).json()

        if "main" in response:
            weather_data = {
                "city": city,
                "temperature": response["main"]["temp"],
                "description": response["weather"][0]["description"],
                "humidity": response["main"]["humidity"]
            }
        else:
            error_message = "Wrong Input / No City Found"

    return render(request, "adminapp/weather.html", {
        "weather": weather_data,
        "error": error_message
    })


def logout_view(request):
    request.session.flush()
    return redirect('login')