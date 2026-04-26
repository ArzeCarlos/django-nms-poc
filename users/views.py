import json
import logging

from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from pydantic import ValidationError
from users.decorators.auth import auth_required
from users.decorators.roles import role_required
from users.models import User
from users.schemas.create_user import UserCreateSchema
from users.services.jwt_service import get_jwt_token
from users.helpers.pwd import hash_password, check_password

logger = logging.getLogger("user_actions")

# Crear usuario
@csrf_exempt
def create_user(request):
    if request.method != "POST":
        return JsonResponse(
            {"error": "Método no permitido"},
            status=405
        )

    try:
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse(
                {
                    "success": False,
                    "error": "INVALID_JSON",
                    "message": "JSON inválido"
                },
                status=400
            )

        dto = UserCreateSchema(**data)

        user = User.objects.create(
            username=dto.username,
            email=dto.email,
            fullname=dto.fullname,
            phone=dto.phone,
            role=dto.role,
            photo=dto.photo,
            password=hash_password(dto.password),
        )

        token = get_jwt_token(user.id)

        logger.info(f"Usuario creado: {user.username}")

        return JsonResponse({
            "success": True,
            "data": {
                "id": str(user.id),
                "username": user.username,
                "email": user.email,
                "fullname": user.fullname,
                "role": user.role,
                "token": token,
            }
        }, status=201)

    except ValidationError as e:
        logger.warning(f"Error de validación: {e.errors()}")

        errors = {}

        for err in e.errors():
            field = err["loc"][0]

            if field == "username":
                msg = "El usuario debe tener al menos 3 caracteres"
            elif field == "password":
                msg = "La contraseña no cumple los requisitos"
            elif field == "email":
                msg = "Email inválido"
            elif field == "phone":
                msg = "El teléfono debe tener al menos 7 caracteres"
            elif field == "fullname":
                msg = "El nombre completo es obligatorio"
            else:
                msg = err["msg"]

            errors[field] = msg

        return JsonResponse({
            "success": False,
            "error": "VALIDATION_ERROR",
            "message": "Error de validación",
            "fields": errors
        }, status=400)

    except Exception as e:
        logger.error(f"Error creando el usuario: {str(e)}")

        return JsonResponse({
            "success": False,
            "error": "INTERNAL_ERROR",
            "message": "Error interno del servidor"
        }, status=500)
# Login
@csrf_exempt
def login(request):

    if request.method != "POST":
        return JsonResponse({"error": "Método no permitido"}, status=405)

    try:
        data = json.loads(request.body)

        username = data.get("username")
        password = data.get("password")

        if not username or not password:
            return JsonResponse({"error": "usuario y contraseña requeridos"}, status=400)

        user = User.objects.filter(
            username=username,
            is_delete=False
        ).first()

        if not user:
            return JsonResponse(
                {"error": "Las credenciales no son validas"},
                status=401
            )

        if not check_password(password, user.password):
            return JsonResponse(
                {"error": "Las credenciales no son validas"},
                status=401
            )

        # update login info
        user.last_login_at = timezone.now()
        user.is_connected = True
        user.save()

        token = get_jwt_token(user.id)

        logger.info(f"Usuario logueado: {user.username}")

        return JsonResponse({
            "id": str(user.id),
            "username": user.username,
            "fullname": user.fullname,
            "role": user.role,
            "photo": user.photo,
            "token": token,
        })

    except Exception as e:
        logger.error(f"Error de login: {str(e)}")
        return JsonResponse({"error": str(e)}, status=400)


# Simple test endpoint
@csrf_exempt
@auth_required
@role_required("ADMIN")
def inicio(request):
    logger.info("Entraron a la vista inicio")
    return JsonResponse({"ok": True})

