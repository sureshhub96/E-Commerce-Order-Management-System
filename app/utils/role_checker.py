from fastapi import Depends, HTTPException, status

from app.dependencies import get_current_user


def admin_only(current_user=Depends(get_current_user)):
    """
    Allow only Admin users.
    """
    if current_user.role.lower() != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Admin can perform this action."
        )

    return current_user


def customer_only(current_user=Depends(get_current_user)):
    """
    Allow only Customer users.
    """
    if current_user.role.lower() != "customer":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only Customer can perform this action."
        )

    return current_user