# Input của bài toán là gì?
# Input của bài toán gồm:
# Danh sách sản phẩm (products), mỗi sản phẩm có:
# id: mã sản phẩm
# name: tên sản phẩm
# price: giá sản phẩm
# Các Query Parameter:
# keyword (kiểu string, không bắt buộc): dùng để tìm kiếm sản phẩm theo tên.
# max_price (kiểu float, không bắt buộc): dùng để lọc sản phẩm có giá nhỏ hơn hoặc bằng giá này.

# Output mong muốn là gì?
# API sẽ trả về danh sách sản phẩm phù hợp với điều kiện tìm kiếm.
# Nếu không truyền tham số nào thì trả về tất cả sản phẩm.
# Nếu có keyword thì trả về các sản phẩm có tên chứa từ khóa (không phân biệt chữ hoa, chữ thường).
# Nếu có max_price thì trả về các sản phẩm có giá nhỏ hơn hoặc bằng giá đó.
# Nếu có cả hai tham số thì chỉ trả về các sản phẩm thỏa mãn cả hai điều kiện.
# Nếu max_price < 0 thì trả về lỗi:
# {
#     "detail": "max_price không được âm"
# }

# Đề xuất giải pháp xử lý bài toán
# Em sẽ xây dựng API GET /products.
# Các bước xử lý:

# Kiểm tra giá trị max_price.
# Nếu nhỏ hơn 0 thì báo lỗi.
# Nếu không có keyword và max_price thì trả về toàn bộ danh sách sản phẩm.
# Duyệt từng sản phẩm trong danh sách.
# Kiểm tra sản phẩm có thỏa mãn điều kiện tìm kiếm hay không.
# Nếu thỏa mãn thì thêm vào danh sách kết quả.
# Sau khi duyệt xong thì trả về danh sách kết quả.

# Thiết kế các bước xử lý bài toán
# Bước 1: Nhận dữ liệu từ Query Parameter (keyword, max_price).
# Bước 2: Kiểm tra max_price.
# Nếu max_price < 0 -> trả về lỗi "max_price không được âm".
# Bước 3: Nếu không truyền keyword và max_price -> trả về toàn bộ danh sách sản phẩm.
# Bước 4: Duyệt từng sản phẩm trong danh sách.
# Bước 5: Kiểm tra điều kiện:
# Chỉ có keyword -> kiểm tra tên sản phẩm có chứa từ khóa.
# Chỉ có max_price -> kiểm tra giá sản phẩm ≤ max_price.
# Có cả hai -> phải thỏa mãn cả hai điều kiện.
# Bước 6: Thêm sản phẩm thỏa mãn vào danh sách kết quả.
# Bước 7: Trả về danh sách sản phẩm tìm được.

from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=422,
            detail="max_price không được âm"
        )
    if keyword is None and max_price is None:
        return products
    result_products = []
    for product in products:
        if keyword is not None and max_price is None:
            if keyword.lower() in product["name"].lower():
                result_products.append(product)
        elif keyword is None and max_price is not None:
            if product["price"] <= max_price:
                result_products.append(product)
        else:
            if keyword.lower() in product["name"].lower() and product["price"] <= max_price:
                result_products.append(product)
    return result_products