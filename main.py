from data import load_data
from product import add_product,del_product,update_product
from inventory import import_product, export_product, view_inventory

def show_menu():
    """Hiển thị menu chính"""
    print("\n" + "=" * 50)
    print("     QUẢN LÝ NHẬP - XUẤT - TỒN KHO")
    print("=" * 50)
    print("1. Quản lý danh mục sản phẩm")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Xem tồn kho")
    print("5. Thoát")
    print("=" * 50)

def show_product_menu():
    print("\n===== QUẢN LÝ DANH MỤC SẢN PHẨM =====")
    print("1. Thêm sản phẩm")
    print("2. Sửa sản phẩm")
    print("3. Xóa sản phẩm")
    print("4. Quay lại")

data = load_data()

while True:
    show_menu()
    choice = input("Chọn chức năng (1-5): ").strip()
    
    if choice == '1':

        while True:
            show_product_menu()
            sub_choice = input("Chọn chức năng: ").strip()

            if sub_choice == '1':
                add_product(data)

            elif sub_choice == '2':
                update_product(data)

            elif sub_choice == '3':
                del_product(data)

            elif sub_choice == '4':
                break

            else:
                print("Lựa chọn không hợp lệ!")
    elif choice == '2':
        import_product(data)
    elif choice == '3':
        export_product(data)
    elif choice == '4':
        view_inventory(data)
    elif choice == '5':
        print("Cảm ơn bạn đã sử dụng chương trình!")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5!")
    
    input("\nNhấn Enter để tiếp tục...")
