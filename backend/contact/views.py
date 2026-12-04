
from django.shortcuts import render
from django.http import JsonResponse
from .models import Contact
import json

def save_contact(request):
    if request.method == "POST":
        data = json.loads(request.body)

        Contact.objects.create(
            name=data.get("name"),
            email=data.get("email"),
            message=data.get("message")
        )

        return JsonResponse({"message": "Message saved successfully!"})

    return JsonResponse({"error": "Invalid request"}, status=400)
