class AccountNotFoundError(Exception):
    """Lançada quando uma conta não é encontrada no banco de dados."""
    pass


class BusinessError(Exception):
    """Lançada para qualquer violação de regra de negócio (saldo insuficiente, valor negativo, etc.)."""
    def __init__(self, message: str):
        super().__init__(message)