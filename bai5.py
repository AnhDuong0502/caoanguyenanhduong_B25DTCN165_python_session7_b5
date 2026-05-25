raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:

    try:

        choice = int(input("""
===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====
1. Hiển thị chuỗi mã vạch gốc
2. Giải mã, làm sạch và in báo cáo kiểm kê
3. Tra cứu nhanh theo đuôi Serial
4. Thoát chương trình

Nhập lựa chọn của bạn (1-4): """))

        match choice:

            case 1:

                print("\nDỮ LIỆU GỐC:")
                print(raw_batch)

            case 2:

                product_list = raw_batch.split(';')

                total_product = 0
                valid_product = 0

                print("\n===== BÁO CÁO KIỂM KÊ =====")

                print(f"{'MÃ SP':<10}{'XUẤT XỨ':<12}{'NĂM SX':<12}{'SERIAL':<12}{'TRẠNG THÁI'}")

                for product in product_list:

                    product = product.strip().upper()

                    product_info = product.split('-')

                    product_code = product_info[0]

                    country_code = product_info[1]

                    manufacture_year = "20" + product_info[2]

                    serial = product_info[3]

                    total_product += 1

                    if serial.isdigit():

                        status = "Pass"
                        valid_product += 1

                    else:

                        status = "Lỗi Serial - Reject"

                    print(f"{product_code:<10}{country_code:<12}{manufacture_year:<12}{serial:<12}{status}")

                print(f"\nĐã giải mã thành công {valid_product} sản phẩm hợp lệ / Tổng số {total_product} sản phẩm.")

            case 3:

                search_serial = input("Nhập 2 số cuối serial cần tìm: ").strip()

                product_list = raw_batch.split(';')

                found = False

                for product in product_list:

                    product = product.strip().upper()

                    product_info = product.split('-')

                    product_code = product_info[0]

                    country_code = product_info[1]

                    manufacture_year = "20" + product_info[2]

                    serial = product_info[3]

                    if serial[-2:] == search_serial:

                        print("\n===== THÔNG TIN SẢN PHẨM =====")

                        print(f"Mã SP     : {product_code}")

                        print(f"Xuất xứ   : {country_code}")

                        print(f"Năm SX    : {manufacture_year}")

                        print(f"Serial    : {serial}")

                        found = True

                if not found:

                    print("Không tìm thấy sản phẩm phù hợp")

            case 4:

                print("Đóng ca kiểm kho. Chào tạm biệt!")
                break

            case _:

                print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")

    except:

        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")