from django.shortcuts import render, redirect
from django.http import HttpResponse
from core.models import UserProfile
from core.models import Volunteer
from core.models import User

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
import joblib
import json
import os

from .train_bot import model, vectorizer  
from .utils import get_response    

from .models import Message
from django.contrib import messages
# from django.contrib.auth import login

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def signup(request):
    print("Rendering signup page")
    if request.method == "POST":
        name = request.POST.get("name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        print(f"Received signup data: {name}, {username}, {email}")
        if not name or not username or not email or not password:
            return HttpResponse("All fields are required.", status=400)
        user = UserProfile.objects.filter(email).first()
        if user:
            messages.error(request, "Already you are Registerd. You can now log in.")
            return redirect("/siginup/")
        # Save the user profile
        UserProfile(
            name=name,
            username=username,
            email=email,
            password=password
        ).save()
        
        messages.success(request, "Signup successful. You can now log in.")
        return redirect("/login/")
    return render(request, 'signup.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = UserProfile.objects.filter(username=username, password=password).first()
        if user:
           
            # return redirect("/volunteer_dashboard/")
            # return redirect("volunteer_dashboard", user_id=request.user.id)
            return redirect(f"/volunteer_dashboard/?user_id={user.user_id}")

            
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'login.html')

def report_disaster(request):
            return render(request, 'report_disaster.html')

def catch_all(request):
    return render(request,'chat.html')
    return render(request, "chat.html", {"messages": messages})

def doRepoert(request):
    if request.method == "POST":
        disaster_type = request.POST.get("disaster_type")
        location = request.POST.get("location") 
        description = request.POST.get("description")
        if not disaster_type or not location or not description:
            return HttpResponse("All fields are required.", status=400)
        # Process the report data
        print(f"Disaster Type: {disaster_type}, Location: {location}, Description: {description}") 
        User(
            disaster_type=disaster_type,
            location=location,
            description=description,
            phone_number=request.POST.get("phone"),
            name=request.user.username if request.user.is_authenticated else "Anonymous",
            ).save()   
        
          
        # Handle the report submission logic here
        # For example, save the report to the database
        #wanted to send sucess message to the user
        messages.success(request, "Report submitted successfully.")
        return redirect("/report/")
    return render(request, "report_disaster.html")



BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, "chatbot_model.pkl"))
vectorizer = joblib.load(os.path.join(BASE_DIR, "vectorizer.pkl"))

with open(os.path.join(BASE_DIR, "intents.json")) as f:
    intents = json.load(f)

def chatbot_response(request):
    user_input = request.GET.get("message")

    if not user_input or user_input.strip() == "":
        return JsonResponse({"response": "Please type a message to get help."})

    try:
        input_vec = vectorizer.transform([user_input])
        tag = model.predict(input_vec)[0]  # e.g., "flood", "fire"
        response = get_response(tag)
    except Exception as e:
        return JsonResponse({"response": f"Error: {str(e)}"})

    return JsonResponse({"response": response})

from django.shortcuts import get_object_or_404
def volunteer_dashboard(request):

    user_id = request.GET.get("user_id")
    user = UserProfile.objects.raw("SELECT * FROM relief_project.core_userprofile where user_id = %s", user_id)[0]
    
    
    print(user.name)
    
    return render(request, "volunteer_dashboard.html", {"user": user})
    # return render(request, 'volunteer_dashboard.html',{"User":user})


