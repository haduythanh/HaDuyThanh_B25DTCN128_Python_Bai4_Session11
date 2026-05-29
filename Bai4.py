# 1. Khởi tạo danh sách sản phẩm ban đầu
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

# Vòng lặp chính quản lý menu chức năng
while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for index, prod in enumerate(product_list, 1):
                qty = prod["quantity"]
                if qty == 0:
                    status = "Hết hàng"
                elif qty <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | Giá: {prod['price']} | Tồn kho: {qty} | Đã bán: {prod['sold']} | Trạng thái: {status}")
                
    elif choice == "2":
        search_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == search_id:
                found_product = prod
                break
                
        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần mua!")
        else:
            input_qty = input("Nhập số lượng khách mua: ").strip()
            
            if not input_qty.isdigit():
                print("Vui lòng nhập một số nguyên hợp lệ!")
            else:
                buy_qty = int(input_qty)
                
                if buy_qty <= 0:
                    print("Số lượng mua phải là một số nguyên dương!")
                elif buy_qty > found_product["quantity"]:
                    print(f"Số lượng tồn kho không đủ để bán! (Hiện còn: {found_product['quantity']})")
                else:
                    found_product["quantity"] -= buy_qty
                    found_product["sold"] += buy_qty
                    total_payment = found_product["price"] * buy_qty
                    print(f"Bán hàng thành công! Khách cần thanh toán: {total_payment} VNĐ")

    elif choice == "3":
        search_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == search_id:
                found_product = prod
                break
                
        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần nhập thêm!")
        else:
            input_qty = input("Nhập số lượng nhập thêm: ").strip()
            
            if not input_qty.isdigit():
                print("Vui lòng nhập một số nguyên hợp lệ!")
            else:
                import_qty = int(input_qty)
                
                if import_qty <= 0:
                    print("Số lượng nhập thêm phải là một số nguyên dương!")
                else:
                    found_product["quantity"] += import_qty
                    print(f"Đã nhập thêm {import_qty} sản phẩm vào kho thành công!")

    elif choice == "4":
        total_sold_all = 0
        for prod in product_list:
            total_sold_all += prod["sold"]
        
        if total_sold_all == 0:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            print("Chưa có doanh thu phát sinh.")
        else:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            total_revenue = 0
            best_seller_name = ""
            max_sold_qty = -1
            
            for index, prod in enumerate(product_list, 1):
                prod_revenue = prod["price"] * prod["sold"]
                total_revenue += prod_revenue
                
                print(f"{index}. {prod['product_name']} | Đã bán: {prod['sold']} | Doanh thu: {prod_revenue}")
                
                if prod["sold"] > max_sold_qty:
                    max_sold_qty = prod["sold"]
                    best_seller_name = prod["product_name"]
            
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller_name}")

    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 5.")
