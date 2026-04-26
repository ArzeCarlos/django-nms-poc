from django.http import JsonResponse


def create_device(request):
    if request.method != 'POST':
        return JsonResponse(
            {"error": "Method not allowed"},
            status=405
        )

