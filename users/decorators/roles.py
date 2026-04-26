from functools import wraps
from django.http import JsonResponse

def role_required(*roles):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            user = getattr(request, "jwt_user", None)

            if not user:
                return JsonResponse({"error": "No user"}, status=401)

            if user.role not in roles:
                return JsonResponse(
                    {"error": f"Forbidden. Role: {user.role}"},
                    status=403
                )

            return view_func(request, *args, **kwargs)

        return wrapper
    return decorator