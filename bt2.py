product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def sxtc(item):
    rating = float(item[3])
    price = int(item[2])

    return(-rating,price)

# case 1:
def render(product_list):
    print('--- DANH SÁCH TEM NHÃN ---')

    for item in product_list:
        # xoá -
        part = item.split('-')



        if len(part) < 4:
            print(f"sai câu trúc ")

            break
        
        if not part[2].isdigit():
            print("Dữ liệu ko hợp lệ ")

            break

        print(f"MÃ: {part[0]:<10} | Tên:{part[1]:<15} | Giá: {int(part[2]):<10} | Rating: {part[3]} *")

# case 2:
def arrange(product_list):
    print('--- SẮP XẾP SẢN PHẨM ---')
    clean_list = []
    for item in product_list:
        part = item.split('-')
        if len(part) == 4 and part[2].isdigit():
            clean_list.append(part)
        else:
            print(f"Bỏ qua sản phẩm {part[0]} do sai cấu trúc dữ liệu")
    
    clean_list.sort(key=sxtc)
    
    print('Đã sắp xếp thành công! Cập nhật danh sách:')
    for i, item in enumerate(clean_list, 1):
        print(f"{i}. {item[0]}-{item[1]}-{item[2]}-{item[3]}")

# CHỨC NĂNG 3: TÍNH TỔNG GIÁ TRỊ
def toltal(product_list):
    print('--- TỔNG GIÁ TRỊ KHO ---')
    prices = []
    for item in product_list:
        part = item.split('-')
        if len(part) == 4 and part[2].isdigit():
            prices.append(int(part[2]))
        else:
            print(f"Bỏ qua sản phẩm {part[0]} do sai cấu trúc dữ liệu")
    
    tong = sum(prices)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {tong:,} VND.")

# CHỨC NĂNG 4: ĐÓNG HỆ THỐNG
def out():
    print("Đang đóng hệ thống... Tạm biệt!")


choice  = 0 
while True: 
    choice = input('''
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
Chọn chức năng (1-4):
''')
    
    if choice.isdigit():
        print("Nhập số ")
    
    if choice < '1' or choice > '4' :
        print("Nhập chức năng từ : 1-4")

    match choice:
        case '1':
            print("")
            render(product_list)
        case '2':
            print("")
            arrange(product_list)
        case '3':
            print("")
            toltal(product_list)
        case '4':
            print("")
            out(product_list)


