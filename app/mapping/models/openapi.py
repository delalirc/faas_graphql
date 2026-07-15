from typing import Any, Dict
from pydantic import BaseModel, Field
import yaml  # type: ignore [import-untyped]

from app.utils.misc.exceptions import CustomBaseException


class OpenAPISpecifications(BaseModel):
    specifications: Dict[str, Any] = Field(default={})

    def model_post_init(self, __context: Any) -> None:
        self.specifications = self.__get_open_api_specifications()

    def __get_open_api_specifications(self) -> Any:
        try:
            with open("./app/api/swagger/swagger.yaml") as f:
                open_api_spec = yaml.load(f, Loader=yaml.Loader)
                return open_api_spec
        except BaseException as e:
            raise CustomBaseException(
                "OPENAPI_ERROR",
                f"Error loading OpenAPI specifications: {e}",
                500,
            )
