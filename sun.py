import random

# Key để mở khóa
KEY_CAN_DUNG = "Ctevclsunwin"

def check_key():
    key = input("🔑 Nhập key để sử dụng: ").strip()
    if key == KEY_CAN_DUNG:
        print("✅ Mở khóa thành công!\n")
        return True
    else:
        print("❌ Key không hợp lệ!")
        return False

def du_doan(phien: str, accuracy: int):
    if not phien.isdigit():
        print("⚠️ Nhập mã phiên hợp lệ!")
        return
    
    # Tính tổng các chữ số trong mã phiên
    tong = sum(int(ch) for ch in phien)
    ngau_nhien = random.randint(1, 100)
    ketqua = "XỈU ⚪" if tong % 2 == 0 else "TÀI ⚫"

    # Áp dụng độ chính xác: nếu random vượt ngưỡng thì đảo ngược kết quả
    if ngau_nhien > accuracy:
        ketqua = "XỈU ⚪" if "TÀI" in ketqua else "TÀI ⚫"

    # Sinh xúc xắc
    while True:
        dice = [random.randint(1,6) for _ in range(3)]
        tongXS = sum(dice)
        if (ketqua == "TÀI ⚫" and tongXS > 10) or (ketqua == "XỈU ⚪" and tongXS <= 10):
            break

    print(f"\n📌 Dự đoán: {ketqua}")
    print(f"🎲 Xúc xắc: {dice[0]} - {dice[1]} - {dice[2]} = {tongXS}")
    print(f"🎯 Tỷ lệ chính xác: {accuracy}%\n")

def main():
    if not check_key():
        return

    while True:
        phien = input("👉 Nhập mã phiên (hoặc 'exit' để thoát): ").strip()
        if phien.lower() == "exit":
            print("👋 Tạm biệt!")
            break
        try:
            accuracy = int(input("🎯 Nhập độ chính xác (75-99): ").strip())
            if accuracy < 75 or accuracy > 99:
                print("⚠️ Độ chính xác phải trong khoảng 75-99!")
                continue
        except ValueError:
            print("⚠️ Vui lòng nhập số hợp lệ!")
            continue

        du_doan(phien, accuracy)

if __name__ == "__main__":
    main()
