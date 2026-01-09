from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

def home(request):

    city = request.POST.get('city', 'Gwalior')

    weather_url = "https://api.openweathermap.org/data/2.5/weather"
    weather_params = {
        'q': city,
        'appid': 'c86391829bb4124eae9cdfd5997c74ce',
        'units': 'metric'
    }

    # Default background image
    image_url = "https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg"
    exception_occurred = False

    try:
        # WEATHER API
        weather_response = requests.get(weather_url, params=weather_params, timeout=5)
        weather_data = weather_response.json()

        # ✅ Validate city
        if weather_data.get("cod") != 200:
            raise ValueError("Invalid city")

        description = weather_data['weather'][0]['description']
        icon = weather_data['weather'][0]['icon']
        temp = weather_data['main']['temp']

        # GOOGLE IMAGE API (only if POST)
        if request.method == "POST":
            google_url = "https://www.googleapis.com/customsearch/v1"
            google_params = {
                'key': 'AIzaSyD8NfhgcTcr95Zq5SCQ8PDme44Crhna0fQ',
                'cx': '01b654bca7e84d60',
                'q': f"{city} city landscape",
                'searchType': 'image',
                'imgSize': 'xlarge',
                'num': 1
            }

            google_response = requests.get(google_url, params=google_params, timeout=5).json()
            items = google_response.get("items")

            if items:
                image_url = items[0]['link']

    except Exception:
        exception_occurred = True
        messages.error(request, f"Could not fetch weather for {city}")
        city = "Gwalior"
        description = "clear sky"
        icon = "01d"
        temp = "--"

    context = {
        'description': description,
        'icon': icon,
        'temp': temp,
        'day': datetime.date.today(),
        'city': city,
        'exception_occurred': exception_occurred,
        'image_url': image_url,
    }

    return render(request, 'weatherapp/index.html', context)
