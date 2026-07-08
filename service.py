from datetime import datetime
from sqlalchemy.orm import Session
from models import DiscountModel


class DiscountNotFoundException(Exception):

    def __init__(self, discount_id: int):
        self.discount_id = discount_id
        super().__init__(f"Discount with id {discount_id} not found")


def delete_discount(db: Session, discount_id: int) -> DiscountModel:
    discount = (
        db.query(DiscountModel)
        .filter(
            DiscountModel.id == discount_id,
            DiscountModel.is_deleted == False,
        )
        .first()
    )

    if discount is None:
        raise DiscountNotFoundException(discount_id)

    try:
        discount.is_deleted = True  # type: ignore
        discount.deleted_at = datetime.now()  # type: ignore
        db.commit()
        db.refresh(discount)
    except Exception:
        db.rollback()
        raise

    return discount
