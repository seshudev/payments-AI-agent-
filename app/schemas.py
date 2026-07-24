from pydantic import BaseModel


class TransactionCreate(BaseModel):

    customer_name: str
    amount: float
    status: str



class TransactionResponse(BaseModel):

    id: int
    customer_name: str
    amount: float
    status: str


    class Config:
        from_attributes = True