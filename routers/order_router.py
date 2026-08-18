from fastapi import APIRouter, Depends
from middleware.role_middleware import RequireRole
from schemas.order_schema import (
    AssignOrderRequest,
    TrackOrderRequest,
    UpdateOrderStatusRequest,
)
from services.order_serivce import assign_order, track_order, update_order_status

router = APIRouter()


@router.post("/assign", dependencies=[Depends(RequireRole("DISPATCHER"))])
def assign_order_endpoint(data: AssignOrderRequest):
    return assign_order(data)


@router.patch("/status", dependencies=[Depends(RequireRole("DISPATCHER", "DRIVER"))])
def update_order_status_endpoint(data: UpdateOrderStatusRequest):
    return update_order_status(data)


@router.get(
    "/track",
    dependencies=[Depends(RequireRole("DISPATCHER", "DRIVER", "CUSTOMER_SUPPORT"))],
)
def track_order_endpoint(order_id: int):
    data = TrackOrderRequest(order_id=order_id)

    return track_order(data)
