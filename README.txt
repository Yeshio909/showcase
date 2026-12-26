PUT IT ONLINE (free)
1. On github.com create a public repository named "showcase".
2. Upload index.html, products.csv and the images folder.
3. Settings > Pages > Deploy from a branch > main > / (root) > Save.
4. Your item page is https://YOURNAME.github.io/showcase/?id=JW-001
5. Scan test on a phone, then make QR codes:  python make_qr.py https://YOURNAME.github.io/showcase/

ADD A PRODUCT
Add a row to products.csv (or your Google Sheet) with a new id and put its photo in images/.
rate_per_sqft: fill it only for custom signs. It turns on the sign designer and the price by size.
price: leave it empty to show "Price on request".
base_height_cm: turns on the height chooser (JW-001). weight_g is the total weight PrusaSlicer shows at that height, and rate_per_g is the charge per gram. The page works out every other height from these. Set price to weight_g x rate_per_g, for the product cards. instant_max_cm is the tallest size that shows a price.
options: lets buyers choose a version, written as Name=price|Name=price (see JW-006). Add =images/file.webp after a price to switch the picture (see JW-007). options_title and options_note set the heading and small text. Set price to the first one.
designer: write plaque to turn on the plaque designer. extra_photo and extra_note add a second picture.
spin: leave it empty. JW-001 uses 24 pictures in images/JW-001-spin for the turning view.

USING GOOGLE SHEETS (optional)
Import products.csv into a new Sheet, publish only that tab as CSV, and paste the link into SHEET_CSV_URL in index.html.
Everything in the published tab is public, so keep costs and sales records elsewhere.
