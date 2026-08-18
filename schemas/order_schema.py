from pydantic import BaseModel


class AssignOrderRequest(BaseModel):
    order_id: int
    driver_id: int


class UpdateOrderStatusRequest(BaseModel):
    order_id: int
    status: str


class TrackOrderRequest(BaseModel):
    order_id: int
