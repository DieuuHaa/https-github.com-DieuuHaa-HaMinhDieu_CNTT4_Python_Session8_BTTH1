# 1
#input: 
# input: cho ng dùng nhập vào lựa chọn chức năng trong menu
# nhập vào tên shop tên sp, mô tả sp, danh mục sp, dsach từ khóa, mã giảm giá, từ khóa cần tìm, từ khóa thay thế
# output 
# tên shop sau chuẩn hóa
# tên sản phẩm viết hoa chữ cái đầu
# mô tả sản phẩm
# độ dài mô tả
# danh mục sản phẩm viết thường
# Dsach từ khóa
# slg từ khóa
# mô tả viết thường / viết hoa
# kết quả kiểm tra mã giảm giá
# kết quả tìm kiếm và thay thế từ khóa
# các thông báo lỗi nếu nhập sai
# giải pháp 
# sdung strip để xóa khoảng trắng
# sdung title(), lower(), upper() để chuẩn hoa chữ cái
# replace()	dùng để thay thế chuỗi, find() để tìm kiếm
# split() dùng tách chuỗi
# count() đếm số lần xuất hiện
# isalnum()	Kiểm tra chữ và số
# isdigit()	Kiểm tra nhập menu là số
# # thiết kế thuật toán
# khởi tạo các biến rỗng
# tạo vòng lặp vô hạn để hiển thị menu
# người dùng nhập lựa chọn
# nếu lựa chọn không phải số:
# thông báo lỗi
# quay lại menu
# ép kiểu lựa chọn sang int
# dùng match case để xử lý menu
# nếu chọn 1 thì cho người dùng nhập thông tin sản phẩm, kiểm tra dữ liệu rỗng, chuẩn hóa dữ liệu bằng strip(), title(), lower()
# tách danh sách từ khóa bằng split() và cho hiển thị thống kê sản phẩm
# nếu chọn 2 cho ng dùng  nhập tên shop dùng strip(), lower(), replace() thêm từ shop-, hiển thị tên shop sau chuẩn hóa
# nếu chọn 3 cho ng dùng nhập mã giảm giá kiểm tra các lỗi 
# nếu hợp lệ thì thêm vào danh sách mã giảm giá và hiển thị danh sách mã giảm giá
# nếu chọn 4 cho nhập từ khóa cần tìm và nhập từ khóa thay thế nếu từ khóa tồn tại, dùng count() để đếm số lần xuất hiện
# dùng replace() để thay thế và cho hiển thị kết quả, nếu không tìm thấy và in thông báo không tìm thấy từ khóa
# nếu chọn 5:
# thông báo thoát chương trình kết thúc vòng lặp
# nếu chọn sai thì thông báo lựa chọn không hợp lệ
# 2
shop_name = ""
product_name = ""
product_description = ""
product_category = ""
keyword_list = []
discount_code_list = []
while True:
    print("\n+=====================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG SHOPEE            |")
    print("+=====================================================+")
    print("|  1. Nhập và phân tích thông tin sản phẩm           |")
    print("|  2. Chuẩn hóa tên shop                             |")
    print("|  3. Kiểm tra mã giảm giá hợp lệ                    |")
    print("|  4. Tìm kiếm và thay thế từ khóa trong mô tả       |")
    print("|  5. Thoát chương trình                             |")
    print("+=====================================================+")

    choice = input("Mời bạn chọn chức năng(1-5): ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)

    match choice:
        case 1:
            shop_name = input("Nhập tên shop: ").strip()
            if shop_name == "":
                print("Tên shop không được bỏ trống")
                continue
            product_name = input(
                "Nhập tên sản phẩm: "
            ).strip().title()
            product_description = input(
                "Nhập mô tả sản phẩm: "
            ).strip()
            if product_description == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
            product_category = input(
                "Nhập danh mục sản phẩm: "
            ).strip().lower()
            keywords = input(
                "Nhập danh sách từ khóa (cách nhau dấu phẩy): "
            )
            keyword_list = keywords.split(",")
            clean_keywords = []
            for keyword in keyword_list:
                keyword = keyword.strip()
                if keyword != "":
                    clean_keywords.append(keyword)
            keyword_list = clean_keywords
            print("===== BÁO CÁO SẢN PHẨM =====")
            print("Tên shop:", shop_name)
            print("Tên sản phẩm:", product_name)
            print("Mô tả sản phẩm:", product_description)
            print(
                "Độ dài mô tả:",
                len(product_description)
            )
            print(
                "Danh mục sản phẩm:",
                product_category
            )
            print("Danh sách từ khóa:")
            print(keyword_list)
            print(
                "Số lượng từ khóa:",
                len(keyword_list)
            )
            print("\nMô tả viết thường:")
            print(product_description.lower())
            print("\nMô tả viết hoa:")
            print(product_description.upper())

        case 2:

            raw_shop_name = input(
                "Nhập tên shop cần chuẩn hóa: "
            ).strip().lower()
            if raw_shop_name == "":
                print("Tên shop không được bỏ trống")
                continue
            normalized_shop_name = (
                raw_shop_name.replace(" ", "-")
            )
            if not normalized_shop_name.startswith("shop-"):
                normalized_shop_name = (
                    "shop-" + normalized_shop_name
                )
            print("Tên shop ban đầu:", raw_shop_name)
            print(
                "Tên shop chuẩn hóa:",
                normalized_shop_name
            )

        case 3:
            discount_code = input(
                "Nhập mã giảm giá: "
            ).strip()
            if discount_code == "":
                print("Mã giảm giá không được rỗng")
            elif " " in discount_code:
                print(
                    "Mã giảm giá không được chứa khoảng trắng"
                )
            elif len(discount_code) < 6 or len(discount_code) > 12:
                print(
                    "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự"
                )
            elif not discount_code.isupper():
                print(
                    "Mã giảm giá phải được viết hoa toàn bộ"
                )
            elif not discount_code.startswith("SALE"):
                print(
                    "Mã giảm giá phải bắt đầu bằng SALE"
                )
            elif not discount_code.isalnum():
                print(
                    "Mã giảm giá chỉ được chứa chữ cái và chữ số"
                )
            else:
                print("Mã giảm giá hợp lệ")
                discount_code_list.append(discount_code)
                print("Danh sách mã giảm giá:")
                print(discount_code_list)

        case 4:
            if product_description == "":
                print("Chưa có mô tả sản phẩm")
                continue
            find_keyword = input(
                "Nhập từ khóa cần tìm: "
            ).strip()
            replace_keyword = input(
                "Nhập từ khóa thay thế: "
            ).strip()
            if find_keyword in product_description:
                count_keyword = (
                    product_description.count(find_keyword)
                )
                new_description = (
                    product_description.replace(
                        find_keyword,
                        replace_keyword
                    )
                )
                print(
                    "\nSố lần xuất hiện của từ khóa:",
                    count_keyword
                )
                print("\nMô tả sau khi thay thế:")
                print(new_description)
            else:
                print("Không tìm thấy từ khóa")
        case 5:
            print("Thoát chương trình")
            break 
        case _:
            print("Lựa chọn phải từ 1 đến 5")