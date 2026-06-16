from pydantic import BaseModel


# Modelo para os dados que chegam no Login
class LoginIn(BaseModel):
    user_id: int


# Modelo para os dados que a API responde após o Login bem-sucedido
class TokenOut(BaseModel):
    access_token: str
    token_type: str