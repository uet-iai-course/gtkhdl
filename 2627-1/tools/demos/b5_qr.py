import cv2, numpy as np, qrcode
from qrcode.constants import ERROR_CORRECT_L, ERROR_CORRECT_M, ERROR_CORRECT_Q, ERROR_CORRECT_H

text = "https://example.com/khoa-hoc-du-lieu/bai-5"
detector = cv2.QRCodeDetector()

def make(level):
    qr = qrcode.QRCode(version=6, error_correction=level, box_size=10, border=4)
    qr.add_data(text); qr.make(fit=False)
    return np.array(qr.make_image().convert("L"))

def damage(img, share):
    out = img.copy(); n = img.shape[0]; b = 40  # b: viền trắng (4 ô)
    side = int((n - 2 * b) * share ** 0.5)     # hình vuông góc dưới phải, chiếm `share` diện tích mã
    out[n - b - side:n - b, n - b - side:n - b] = 255
    return out

print(f"{'Mức':>4} {'diện tích mất':>14}  kết quả")
for name, level in [("L", ERROR_CORRECT_L), ("M", ERROR_CORRECT_M), ("Q", ERROR_CORRECT_Q), ("H", ERROR_CORRECT_H)]:
    img = make(level)
    for share in [0.10, 0.20, 0.25, 0.30]:
        data, _, _ = detector.detectAndDecode(damage(img, share))
        print(f"{name:>4} {share:>13.0%}  {'đọc đúng' if data == text else 'không đọc được'}")
        if name == "H" and share == 0.25:
            cv2.imwrite("../../img/bai05/qr-damaged-h.png", damage(img, share))
img = make(ERROR_CORRECT_H)
ok = [s for s in np.arange(0.20, 0.351, 0.01) if detector.detectAndDecode(damage(img, s))[0] == text]
print(f"Mức H: đọc đúng đến khoảng {max(ok):.0%} diện tích bị che")
