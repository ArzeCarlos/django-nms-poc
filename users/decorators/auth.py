from functools import wraps
from django.http import JsonResponse
import jwt
from django.conf import settings
from users.models import User


def auth_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        auth_header = request.META.get("HTTP_AUTHORIZATION")

        if not auth_header:
            return JsonResponse({"error": "No token"}, status=401)

        try:
            # Espera: "Bearer <token>"
            parts = auth_header.split(" ")

            if len(parts) != 2:
                return JsonResponse({"error": "Invalid token format"}, status=401)

            token = parts[1]

            payload = jwt.decode(
                token,
                settings.JWT_SECRET,
                algorithms=["HS256"]
            )

            user = User.objects.get(id=payload["user_id"])

            request.jwt_user = user

        except User.DoesNotExist:
            return JsonResponse({"error": "User not found"}, status=401)

        except jwt.ExpiredSignatureError:
            return JsonResponse({"error": "Token expired"}, status=401)

        except jwt.InvalidTokenError:
            return JsonResponse({"error": "Invalid token"}, status=401)

        except Exception:
            return JsonResponse({"error": "Unauthorized"}, status=401)

        return view_func(request, *args, **kwargs)

    return wrapper