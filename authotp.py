import pyotp
import qrcode

# 1. 產生 32 字元的 Base32 隨機密鑰
secret = pyotp.random_base32()
print(f"請把這組 Secret 記下來，待會貼到 HTML 裡：\n👉 {secret}\n")

# 2. 產生標準 otpauth URI
uri = pyotp.totp.TOTP(secret).provisioning_uri(
    name="Free OTP",
    issuer_name="Wanderplan"
)

# 3. 直接在終端機印出 QR Code 供手機掃描（也可存檔）
qr = qrcode.QRCode()
qr.add_data(uri)
qr.print_ascii(invert=True)

# 如果終端機排版跑掉，也可以取消下面這行註解，存成圖片來掃描：
# qrcode.make(uri).save("2fa_qr.png")
