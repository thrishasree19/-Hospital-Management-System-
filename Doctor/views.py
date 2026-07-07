from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import HttpResponse

# Template Views
def doctor_home(request):
    return render(request, 'doctor.html')

def doctor_details(request):
    return render(request, 'doctor_details.html')

def doctor_profile(request):
    return render(request, 'doctor_profile.html')

def doctor_contact(request):
    return render(request, 'doctor_contact.html')

# Dynamic URL Views
def doctor_id_view(request, doctor_id):
    return HttpResponse(f"Doctor ID : {doctor_id}")

def doctor_name_view(request, doctor_name):
    return HttpResponse(f"Doctor Name : {doctor_name}")

# API Views
@api_view(['GET'])
def doctor_home_api(request):
    return Response({"message": "Welcome to Doctor API"})

@api_view(['GET'])
def doctor_details_api(request):
    return Response({
        "doctor_id": "D101",
        "doctor_name": "Dr. Ramesh Kumar",
        "specialization": "Cardiologist",
        "experience": "12 Years",
        "hospital": "City Hospital"
    })

@api_view(['POST'])
def add_doctor_api(request):
    return Response({"message": "Doctor Added Successfully"})

@api_view(['PUT'])
def update_doctor_api(request):
    return Response({"message": "Doctor Updated Successfully"})

@api_view(['DELETE'])
def delete_doctor_api(request):
    return Response({"message": "Doctor Deleted Successfully"})
