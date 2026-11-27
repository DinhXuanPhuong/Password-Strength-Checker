#!/usr/bin/env python3
"""Kiểm tra độ mạnh mật khẩu. Mật khẩu chỉ được xử lý trong bộ nhớ, không lưu, không gửi đi đâu."""
import argparse, getpass, math, re

COMMON = {"123456", "password", "12345678", "qwerty", "123456789", "12345", "1234", "111111",
          "1234567", "dragon", "123123", "baseball", "abc123", "football", "monkey", "letmein",
          "admin", "welcome", "login", "passw0rd", "iloveyou", "000000", "password1", "qwerty123",
          "admin123", "matkhau", "123321", "654321", "1q2w3e4r", "zaq12wsx"}

def pool_size(p):
    size = 0
    if re.search(r"[a-z]", p): size += 26
    if re.search(r"[A-Z]", p): size += 26
    if re.search(r"\d", p): size += 10
    if re.search(r"[^A-Za-z0-9]", p): size += 32
    return size

def has_sequence(p, n=3):
    s = p.lower()
    for i in range(len(s) - n + 1):
        codes = [ord(c) for c in s[i:i + n]]
        if all(codes[j + 1] - codes[j] == 1 for j in range(n - 1)) or \
           all(codes[j] - codes[j + 1] == 1 for j in range(n - 1)):
            return True
    return False

def analyze(p):
    """Trả về dict gồm entropy (bit), mức đánh giá và danh sách gợi ý."""
    tips = []
    if not p:
        return {"entropy": 0.0, "rating": "Rỗng", "tips": ["Chưa nhập mật khẩu."]}
    if p.lower() in COMMON:
        return {"entropy": 0.0, "rating": "Rất yếu", "tips": ["Đây là mật khẩu cực phổ biến, kẻ tấn công thử đầu tiên."]}
    entropy = len(p) * math.log2(pool_size(p))
    if len(p) < 12: tips.append("Nên dài ít nhất 12 ký tự.")
    if not re.search(r"[A-Z]", p) or not re.search(r"[a-z]", p): tips.append("Trộn chữ hoa và chữ thường.")
    if not re.search(r"\d", p): tips.append("Thêm chữ số.")
    if not re.search(r"[^A-Za-z0-9]", p): tips.append("Thêm ký tự đặc biệt.")
    if re.search(r"(.)\1{2,}", p):
        entropy -= 10; tips.append("Tránh lặp một ký tự nhiều lần liên tiếp.")
    if has_sequence(p):
        entropy -= 10; tips.append("Tránh chuỗi liên tiếp như abc hoặc 123.")
    entropy = max(entropy, 0.0)
    for limit, name in ((28, "Rất yếu"), (36, "Yếu"), (60, "Trung bình"), (80, "Mạnh")):
        if entropy < limit:
            rating = name; break
    else:
        rating = "Rất mạnh"
    return {"entropy": round(entropy, 1), "rating": rating, "tips": tips}

def main():
    ap = argparse.ArgumentParser(description="Kiểm tra độ mạnh mật khẩu (không lưu, không gửi đi).")
    ap.add_argument("--password", help="Truyền trực tiếp (không khuyến khích, lưu trong lịch sử lệnh).")
    a = ap.parse_args()
    r = analyze(a.password if a.password is not None else getpass.getpass("Nhập mật khẩu: "))
    print(f"Độ mạnh: {r['rating']} (~{r['entropy']} bit entropy)")
    for t in r["tips"]: print(" -", t)

if __name__ == "__main__":
    main()
