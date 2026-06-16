from fastapi import APIRouter, Depends, status

from src.schemas.transaction import TransactionIn
# AJUSTADO: Puxa a proteção direto do seu novo controlador de autenticação
from src.controllers.auth import get_current_user as login_required

from src.services.transaction import TransactionService
from src.views.transaction import TransactionOut

router = APIRouter(prefix="/transactions", dependencies=[Depends(login_required)])

service = TransactionService()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=TransactionOut)
async def create_transaction(transaction: TransactionIn):
    return await service.create(transaction)