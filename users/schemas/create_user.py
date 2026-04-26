from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
import re

class UserCreateSchema(BaseModel):
    username: str = Field(
        min_length=3,
        max_length=100,
        description="El usuario debe tener mínimo 3 caracteres"
    )

    password: str = Field(
        min_length=6,
        max_length=50,
        description="Contraseña entre 6 y 50 caracteres"
    )

    fullname: str = Field(
        min_length=1,
        max_length=300,
        description="Nombre completo obligatorio"
    )

    phone: str = Field(
        min_length=7,
        max_length=20,
        description="Teléfono válido"
    )

    email: Optional[EmailStr] = Field(
        default=None,
        description="Correo electrónico válido (opcional)"
    )

    role: Optional[str] = Field(
        default="TECHNICIAN",
        description="Rol del usuario"
    )

    photo: Optional[str] = Field(
        default=None,
        description="URL de foto (opcional)"
    )
    
    @field_validator("password")
    @classmethod
    def validate_password(cls, v: str):

        if not re.search(r"[A-Z]", v):
            raise ValueError("La contraseña debe tener al menos una mayúscula")

        if not re.search(r"[a-z]", v):
            raise ValueError("La contraseña debe tener al menos una minúscula")

        if not re.search(r"\d", v):
            raise ValueError("La contraseña debe contener al menos un número")

        return v