class UserNotFound(Exception):
    detail = "Имя пользователя и(или) пароль не совпадают"


class TokenExpired(Exception):
    detail = "Срок действия токена истек"
