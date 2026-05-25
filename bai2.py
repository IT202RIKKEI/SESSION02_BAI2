print("--- BLOOD DONOR SCREENING SYSTEM ---")

# Nhập dữ liệu đầu vào và ép kiểu trực tiếp
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu (Bắt buộc thỏa mãn ĐỒNG THỜI cả tuổi VÀ cân nặng)
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")



# 2. Giải Thích Logic Tại Sao Code Cũ Bị SaiToán tử logic trong lập trình quyết định cách máy tính gom nhóm các mệnh đề đúng/sai:Với toán tử or (Code cũ - SAI): Chỉ cần một bên là True (Đúng) thì toàn bộ biểu thức sẽ là True.Trường hợp 1 (16 tuổi, 55 kg): 16 >= 18 ($\rightarrow$ False), nhưng 55 >= 50 ($\rightarrow$ True). Vì có một vế True nên hệ thống báo ĐỦ ĐIỀU KIỆN $\rightarrow$ Sai luật y tế (chưa đủ tuổi).Trường hợp 2 (22 tuổi, 45 kg): 22 >= 18 ($\rightarrow$ True), còn 45 >= 50 ($\rightarrow$ False). Vẫn có một vế True nên hệ thống lại báo ĐỦ ĐIỀU KIỆN $\rightarrow$ Sai luật y tế (quá nhẹ cân).Với toán tử and (Code mới - ĐÚNG): Bắt buộc cả hai vế phải đồng thời là True thì kết quả mới là True. Nếu có bất kỳ vế nào dính False, hệ thống sẽ lập tức loại bỏ ngay lập tức (else).