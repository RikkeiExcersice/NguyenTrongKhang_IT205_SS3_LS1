while True:
    n = int(input("Nhập số lượng nhân viên: "))
    
    for i in range(n):
        print(f"\n--- Nhập thông tin nhân viên thứ {i+1} ---")
        name = input("Tên nhân viên: ")
        days = int(input("Số ngày đi làm: "))
        
        print(f"=> Nhân viên: {name} | Số ngày công: {days}")
        if days < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")
            
    choice = input("\nBạn có muốn tiếp tục không? (y/n): ").strip().lower()
    if choice == 'n':
        print("Chương trình kết thúc.")
        break
