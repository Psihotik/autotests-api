from pydantic import BaseModel,Field, EmailStr, HttpUrl

class BaseUserSchema(BaseModel):
    """
    Базовая схема данных пользователя с общими полями.

    Содержит основные атрибуты профиля (email и ФИО) и настройки маппинга
    полей между camelCase (формат JSON/API) и snake_case (формат Python).
    Используется как родительский класс для конкретных схем запросов и ответов.

    Attributes:
        email (EmailStr): Электронная почта пользователя.
        last_name (str): Фамилия пользователя (алиас в JSON: `lastName`).
        first_name (str): Имя пользователя (алиас в JSON: `firstName`).
        middle_name (str): Отчество пользователя (алиас в JSON: `middleName`).
    """
    email: EmailStr
    last_name: str = Field(alias="lastName")
    first_name: str = Field(alias="firstName")
    middle_name: str = Field(alias="middleName")

class UserSchema(BaseUserSchema):
    """
    Описание структуры пользователя.
    """
    id: str


class CreateUserRequestSchema(BaseUserSchema):
    """
    Описание структуры запроса на создание пользователя.
    """
    password: str

class CreateUserResponseSchema(BaseModel):
    """
    Описание структуры ответа создания пользователя.
    """
    user: UserSchema