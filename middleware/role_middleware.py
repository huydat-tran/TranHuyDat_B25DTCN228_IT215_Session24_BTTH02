from fastapi import Depends, Header, HTTPException


class RequireRole:
    def __init__(self, *allowed_roles: str):
        self.allowed_roles = allowed_roles

    def __call__(
        self, role: str | None = Header(default=None, alias="X-Role-Identity")
    ):
        if role is None:
            raise HTTPException(
                status_code=403,
                detail={
                    "status": "Rejected",
                    "reason": "Unauthorized action for this role",
                },
            )

        if role not in self.allowed_roles:
            raise HTTPException(
                status_code=403,
                detail={
                    "status": "Rejected",
                    "reason": "Unauthorized action for this role",
                },
            )
