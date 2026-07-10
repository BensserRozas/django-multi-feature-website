from datetime import datetime
import random

from django.shortcuts import render


def home(request):
    return render(request, "home.html")


def basics(request):
    context = {
        "now": datetime.now(),
        "dice": [random.randint(1, 6) for _ in range(3)],
        "sample_students": [
            {"name": "Alex", "student_id": "DEMO-001", "age": 19},
            {"name": "Jamie", "student_id": "DEMO-002", "age": 20},
        ],
    }
    return render(request, "labs/basics.html", context)
