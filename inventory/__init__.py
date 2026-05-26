from data import save_data

from datetime import datetime 
"""
{
    id
    type: IN | OUT,
    timeAt: date() // thời gian hiện tại
    quantity: số lương nhập 
    productId: id mặt hàng 
}
"""
# GHI NHẬN GIAO DỊCH TĂNG KHO
def import_product(data):
 
    product_code = input("Mã sản phẩm: ").strip()

    product_found = None

    # tìm sản phẩm cần nhập kho
    for product in data["products"]:
        if product["code"] == product_code:
            product_found = product
            break

    if product_found is None:
        print("Không tìm thấy sản phẩm cần nhập kho!")
        return

    # nếu tìm thấy sản phẩm thì nhập số lượng cần nhập kho là số dương
    quantity = float(input("Số lượng nhập: "))

    if quantity <= 0:
        print("Số lượng phải lớn hơn 0!")
        return

    data["transactionMaxId"] += 1

    data["transactions"].append({
        "id": data["transactionMaxId"],
        "type": "IN",
        "timeAt": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "quantity": quantity,
        "productId": product_found["id"]
    })

    save_data(data)

    print("Nhập kho thành công!")
    print(f"Mã sản phẩm: {product_found['code']}")
    print(f"Tên sản phẩm: {product_found['name']}")
    print(f"Số lượng nhập: {quantity}")
    
def export_product(data):
    product_code = input("Mã sản phẩm: ").strip()

    product_found = None

    # tìm sản phẩm cần xuất kho
    for product in data["products"]:
        if product["code"] == product_code:
            product_found = product
            break

    if product_found is None:
        print("Không tìm thấy sản phẩm cần xuất kho!")
        return

    # nếu tìm thấy sản phẩm thì nhập số lượng cần xuất kho là số dương
    quantity = float(input("Số lượng xuất: "))

    if quantity <= 0:
        print("Số lượng phải lớn hơn 0!")
        return
    # tính tồn kho hiện tại
    inventory_qty = 0

    for trans in data["transactions"]:
        if trans["productId"] == product_found["id"]:
            if trans["type"] == "IN":
                inventory_qty += trans["quantity"]
            else:
                inventory_qty -= trans["quantity"]

    # kiểm tra tồn kho không được bé hơn số lượng yêu cầu xuất kho
    if quantity > inventory_qty:
        print("Tồn kho không đủ để xuất!")
        print(f"Tồn kho hiện tại: {inventory_qty}")
        print(f"Số lượng yêu cầu xuất: {quantity}")
        return

    data["transactionMaxId"] += 1

    data["transactions"].append({
        "id": data["transactionMaxId"],
        "type": "OUT",
        "timeAt": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "quantity": quantity,
        "productId": product_found["id"]
    })

    save_data(data)

    print("Xuất kho thành công!")
    print(f"Mã sản phẩm: {product_found['code']}")
    print(f"Tên sản phẩm: {product_found['name']}")
    print(f"Số lượng xuất: {quantity}")

def view_inventory(data):
    print (f"ID | MÃ   | TÊN SẢN PHẨM      |  TỒN KHO       ")
    for product in data["products"]:
        quantity = [trans["quantity"] if trans["type"] == "IN" else -trans["quantity"]
                    for trans in data["transactions"]
                    if int(trans["productId"]) == int(product["id"])]
        print (f"{product['id']}  | {product['code']} | {product['name']} | {sum(quantity)}")


