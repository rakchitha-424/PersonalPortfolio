
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Contact
import json

@csrf_exempt
def save_contact(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            Contact.objects.create(
                name=data.get("name"),
                email=data.get("email"),
                message=data.get("message")
            )

            return JsonResponse({
                "message": "Message saved successfully!"
            })

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return JsonResponse({"error": "Invalid request"}, status=400)
