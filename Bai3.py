
            # name_shop ="" HELLO word 02 ")
            # name_product = " may laptop vinlap "
            # describe = " laptop cua vingroup that la xin, dang dong tien bat gao "
            # category = "laptop"
            # keyword_list = "vinlaptop,laotopngon,vinvipromax"

choice = 0

while choice != 5:
    print("===========================HE THONG =================================")
    print("1. Nhập dự liệu SP và xem báo cáo")
    print("2. chuẩn hóa dữ liệu shop")
    print("3. kiểm tra mã giảm giá hợp lệ")
    print("4. tìm kiếm và thay thế từ khóa trong mô tả SP")
    
    while True:
        choice = input("Nhap lua chon : ")
        if(choice.isdigit()):
            choice = int(choice)
            if(choice < 1 or choice > 5):
                print(" ko hop le, nhap trong khoang tu 1 den 5 ")
                continue
        else:
            print("phai nhap số (1 --> 5)")
            continue
        break
    
    match choice:
        case 1:
            print("1. Nhập dự liệu SP và xem báo cáo")
            while True:
                name_shop = input("Nhập tên shop :")
                if(len(name_shop) < 1):
                    print("ko dc bỏ trống")
                    continue
                if(len(name_shop.replace(" ","")) == 0):
                    print("ko dc nhap full khoang trang ")
                    continue
                break
            
            name_product = input("Nhập tên SP : ")
            
            while True:
                describe = input("Nhập mô tả SP : ")
                if(len(describe) < 1):
                    print("ko dc bỏ trống")
                    continue
                if(len(describe.replace(" ","")) == 0):
                    print("ko dc nhap full khoang trang ")
                    continue
                break
            
            category = input("Nhập danh mục SP :")
            keyword = input("Nhập từ khóa tìm kiếm (cách nhau dấu phẩy)")
        
            print(" =============== BAO CAO ====================")
            print("Tên shop : ",name_shop.strip())
            print("Tên SP : ",name_product.strip().title())
            print("Mô Tả SP : ",describe.strip())
            print("độ dài mô tả sp : ",len(describe))
            print("Danh mục SP: ",category.strip().lower())
            print("Danh sách từ khoa :")
            keyword_list = keyword.split(",")
            for i,key in enumerate (keyword_list,1):
                print(f"  keyword thứ {i} : {key}")
            print("số lượng từ khóa tìm kiếm :",len(keyword_list))
            print("Mô tả sp chữ hoa: ",describe.upper())
            print("Mô tả sp chữ thuong: ",describe.lower())
            
        case 2:
            print("Ten shop ban đầu : ",name_shop)
            new_name_shop = "shop-"+name_shop.strip().lower().replace(" ","-")
            print("Tên shop sau chuẩn hóa : ",new_name_shop)
            
        case 3:
            print("3. Kiểm tra tính hợp lệ của ma giam gia")
            while True:
                sale = input("Nhập Mã giảm giá : ")
                if(len(sale) < 1):
                    print("Ko duoc rỗng, nhập lại ! ")
                    continue
                if(sale[:4] != "SALE"):
                    print("Phải bat dau bằng SALE ")
                    continue
                if(sale.find(" ") != -1):
                    print("ko dc chua khoang trắng ")
                    continue
                if(len(sale) < 6 or len(sale) > 12):
                    print("Phải có ít nhất từ 6 den 12 ky tu ")
                    continue
                if(sale.isalnum()) is False:
                    print("hasgtag chi gom chu, so ")
                    continue
                if(sale.isupper() is False):
                    print("Phai nhap chữ in hoa ")
                    continue
                print("sale hợp lệ !")
                
                break
            
            
        case 4:
            print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
            key_word = input("Nhập từ khóa : ")
            if(describe.find(key_word) != -1):
                replace_word = input("Nhập từ thay thế : ")
                print("Đã thay thế, Describe mới : ",describe.replace(key_word,replace_word))
            else:
                print("ko tim thay tu khoa !")
                
        case 5:
            print("thoat")