# Makes a QR code (SVG and PNG) for every item in products.csv.
# Setup once:  pip install "qrcode[pil]"
# Run:         python make_qr.py https://YOURNAME.github.io/showcase/
import csv, os, sys, urllib.parse, qrcode, qrcode.image.svg
if len(sys.argv) != 2: sys.exit("Give your website address, e.g. python make_qr.py https://name.github.io/showcase/")
base = sys.argv[1].rstrip("/") + "/"
os.makedirs("qr", exist_ok=True)
for row in csv.DictReader(open("products.csv", encoding="utf-8-sig")):
    url = base + "?id=" + urllib.parse.quote(row["id"])
    q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=4)
    q.add_data(url); q.make(fit=True)
    q.make_image().save(f"qr/{row['id']}.png")
    q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(f"qr/{row['id']}.svg")
    print(row["id"], url)
