from data import save_data

# THÊM 1 SẢN PHẨM VÀO DATA
def add_product(data):
    code = input("Mã sản phẩm: ")
    name = input("Tên sản phẩm: ")
   
    # kiểm tra mã sản phẩm đã tồn tại chưa
    for product in data["products"]:
        if product["code"] == code:
            print("Mã sản phẩm đã tồn tại, không thể tạo thêm.")
            print(f"ID: {product['id']}")
            print(f"Mã: {product['code']}")
            print(f"Tên: {product['name']}")
            return
   
    # nếu chưa tồn tại thì tạo mới
    data["productMaxId"] += 1
    data["products"].append({ 
    "id": data["productMaxId"],
    "code": code, 
    "name": name})
    save_data(data)

    print("Thêm sản phẩm thành công!")

# XOÁ 1 SẢN PHẨM TRONG DATA
def del_product(data):
    del_code = input("Mã sản phẩm cần xóa: ")

    product_found = None

    # tìm sản phẩm cần xóa
    for product in data["products"]:
        if product["code"] == del_code:
            product_found = product
            break

    if product_found is None:
        print("Không tìm thấy sản phẩm cần xóa!")
        return

    # kiểm tra xem sản phẩm đã có giao dịch phát sinh chưa
    for transaction in data["transactions"]:
        if transaction["productId"] == product_found["id"]:
            print("Không thể xóa sản phẩm vì đã có giao dịch phát sinh.")
            print(f"ID: {product_found['id']}")
            print(f"Mã: {product_found['code']}")
            print(f"Tên: {product_found['name']}")
            return
    
    # nếu chưa có giao dịch phát sinh thì xóa sản phẩm
    data["products"].remove(product_found)
    save_data(data)

    print("Xóa sản phẩm thành công!")
  

def list_product(data):
    pass

# CẬP NHẬT TÊN SẢN PHẨM TRONG DATA
def update_product(data):
    code = input("Nhập mã sản phẩm cần cập nhật: ")

    product_found = None
    
    # tìm sản phẩm cần cập nhật
    for product in data["products"]:
        if product["code"] == code:
            product_found = product
            break
    if product_found is None:
        print("Không tìm thấy sản phẩm cần cập nhật!")
        return
    
    # nếu tìm thấy sản phẩm thì cập nhật tên mới
    new_name = input("Nhập tên sản phẩm mới: ")
    product_found["name"] = new_name
    save_data(data)
    print("Cập nhật sản phẩm thành công!")


