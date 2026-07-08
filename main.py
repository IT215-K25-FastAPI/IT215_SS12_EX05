from datetime import datetime
from fastapi import FastAPI, Depends, Request
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from service import delete_discount, DiscountNotFoundException
from schemas import DiscountResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Discount Delete API")


def build_response(status_code: int, message: str, error, data, path: str):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now().isoformat(),
    }


@app.exception_handler(DiscountNotFoundException)
async def discount_not_found_handler(request: Request, exc: DiscountNotFoundException):
    return JSONResponse(
        status_code=404,
        content=build_response(
            status_code=404,
            message=f"Mã giảm giá với id {exc.discount_id} không tồn tại",
            error="Not Found",
            data=None,
            path=str(request.url.path),
        ),
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=build_response(
            status_code=500,
            message="Đã xảy ra lỗi trong quá trình xử lý",
            error=str(exc),
            data=None,
            path=str(request.url.path),
        ),
    )


@app.delete("/discounts/{discount_id}")
def delete_discount_api(
    discount_id: int, request: Request, db: Session = Depends(get_db)
):

    discount = delete_discount(db, discount_id)

    return build_response(
        status_code=200,
        message=f"Xóa mã giảm giá '{discount.code}' thành công",
        error=None,
        data=DiscountResponse.model_validate(discount).model_dump(),
        path=str(request.url.path),
    )
