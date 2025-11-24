import qrcode
import os
from dotenv import load_dotenv
from urllib.parse import quote

# loads env variables from .env file
load_dotenv()

# helps with special characters
def escape_wifi_value(text):
    if text is None:
        return ""

    text = text.replace("\\", "\\\\")
    text = text.replace(";", "\\;")
    text = text.replace('"', '\\"')
    return text

def create_wifi_qr(ssid, password, security_type="WPA", filename="wifi_qr.png"):
    # escape SSID and PASSWORD
    escaped_ssid = escape_wifi_value(ssid)
    escaped_password = escape_wifi_value(password)

    # if WPA3 not working, try WPA2
    if security_type == "WPA3":
        qr_security = "WPA2"
    else:
        qr_security = security_type
    
    # format wifi connection string:
    # WIFI:T:WPA;S:theNetworkName;P:thePassword;;
    wifi_string = f"WIFI:T:{qr_security};S:{escaped_ssid};P:{escaped_password};;"

    # creates qr code
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=15,
        border=4,
    )

    qr.add_data(wifi_string)
    qr.make(fit=True)
    
    # image to display
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename, "PNG")
    print(f"QR code saved as {filename}")

wifi1_ssid = os.getenv("WIFI_SSID_GF")
wifi1_password = os.getenv("WIFI_PASSWORD_GF")
wifi1_security = os.getenv("WIFI_SECURITY_TYPE_GF")

wifi2_ssid = os.getenv("WIFI_SSID_INV")
wifi2_password = os.getenv("WIFI_PASSWORD_INV")
wifi2_security = os.getenv("WIFI_SECURITY_TYPE_INV")

create_wifi_qr(wifi1_ssid, wifi1_password, wifi1_security, "grupo_futuro_wifi.png")
create_wifi_qr(wifi2_ssid, wifi2_password, wifi2_security, "invitados_wifi.png")

print("QRs created")
