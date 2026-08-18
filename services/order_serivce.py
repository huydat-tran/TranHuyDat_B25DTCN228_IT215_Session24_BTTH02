from schemas.order_schema import (
    AssignOrderRequest,
    TrackOrderRequest,
    UpdateOrderStatusRequest,
)


def assign_order(data: AssignOrderRequest):
    return {
        "message": "Order assigned successfully",
        "order_id": data.order_id,
        "driver_id": data.driver_id,
    }


def update_order_status(data: UpdateOrderStatusRequest):
    return {
        "message": "Order status updated successfully",
        "order_id": data.order_id,
        "status": data.status,
    }


def track_order(data: TrackOrderRequest):
    return {
        "message": "Order tracking information",
        "order_id": data.order_id,
        "status": "IN_TRANSIT",
    }
