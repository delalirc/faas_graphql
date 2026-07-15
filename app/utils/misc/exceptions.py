class CustomBaseException(Exception):
    def __init__(
        self,
        error: str,
        message: str,
        status_code: int = 500,
        *args: object,
    ) -> None:
        self.error = error
        self.message = message
        self.status_code = status_code
        super().__init__(*args)


class IntegrationError(CustomBaseException): ...


class ServiceError(CustomBaseException): ...
