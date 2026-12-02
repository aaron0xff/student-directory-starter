from django.http import JsonResponse
from django.views.decorators.http import require_GET

STUDENTS = [
    {"id": 1, "name": "Ana Popescu", "year": 3},
    {"id": 2, "name": "Radu Ionescu", "year": 3},
]


@require_GET
def student_list(request):
    return JsonResponse({"items": STUDENTS})


@require_GET
def student_detail(request, student_id):
    student = next((s for s in STUDENTS if s["id"] == student_id), None)
    if student is None:
        return JsonResponse({"detail": "Student not found"}, status=404)
    return JsonResponse(student)

@require_GET
def health(request):
    return JsonResponse({"status": "ok"})
