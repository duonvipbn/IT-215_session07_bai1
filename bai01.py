'''
1. Danh sách Test Case phát hiện lỗi
STT 1

Dữ liệu gửi lên: order_id = 999

Kết quả hiện tại: Mã HTTP 200 OK | Body: {"message": "Order not found"}

Kết quả đúng mong muốn: Mã HTTP 404 Not Found | Body: {"detail": "Order not found"}

Lỗi phát hiện: Lỗi trả về mã trạng thái "ảo" (Không tuân thủ tiêu chuẩn RESTful). Khi hệ thống không tìm thấy dữ liệu, bắt buộc phải trả về mã lỗi đầu số 4xx (cụ thể là 404). Việc trả về 200 OK làm các hệ thống tích hợp hoặc Front-end hiểu nhầm là request thành công.

STT 2

Dữ liệu gửi lên: order_id = 1

Kết quả hiện tại: Mã HTTP 200 OK | Body:

JSON
{
  "id": 1,
  "customer_name": "Nguyen Van A",
  "total_amount": 1500000.0,
  "profit_margin": 0.25,
  "supplier_id": "SUP_DELL_01"
}
Kết quả đúng mong muốn: Mã HTTP 200 OK | Body:

JSON
{
  "id": 1,
  "customer_name": "Nguyen Van A",
  "total_amount": 1500000.0
}
Lỗi phát hiện: Lỗi rò rỉ dữ liệu nhạy cảm (Data Leakage). API công khai trả về trực tiếp bản ghi thô từ cơ sở dữ liệu mà không thông qua bộ lọc, làm lộ biên lợi nhuận (profit_margin) và thông tin nhà cung ứng nội bộ (supplier_id).


'''
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]

class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str

class OrderPublic(BaseModel):
    id: int
    customer_name: str
    total_amount: float

@app.get("/orders/{order_id}", response_model=OrderPublic)
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="Order not found"
    )