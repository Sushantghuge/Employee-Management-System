from typing import Any
from pydantic import BaseModel


class Response(BaseModel):
    message: str = None
    data : Any = None