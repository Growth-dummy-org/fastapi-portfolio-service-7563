from pydantic import BaseModel


class Portfolio(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
