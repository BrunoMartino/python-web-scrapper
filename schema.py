from pydantic import BaseModel
from typing import Optional


class Product(BaseModel):
    name: str
    price: Optional[float] = None
    url: str
    mktplace: str
