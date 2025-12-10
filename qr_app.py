import io
import qrcode 
from  qrcode.image.pil import PilImage
from PIL import Image
import streamlit as st


st.set_page_config(page_title="QR-AUTHOR",page_icon="icon.png") 

st.title("QR-AUTHOR")
st.write("paste a link || get the QR")

data = st.text_input("link pls")



col1, col2 = st.columns(2)
with col1:
    fill_color = st.color_picker("QR Color", "#FFFF00")  # yellow
with col2:
    back_color = st.color_picker("Background Color", "#000000")  # black

if st.button("Generate QR code"):
   if not data:
       st.error("please enter some text or a URL first")
   else:
       qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=2,
        )

       qr.add_data(data)
       qr.make(fit=True)

       img = qr.make_image(
    image_factory=PilImage,
    fill_color=fill_color,
    back_color=back_color
)

# Convert to a true PIL image
       img = img.get_image()

# Show QR
       st.image(img, caption="Your QR Code")

# Prepare download
       buf = io.BytesIO()
       img.save(buf, format="PNG")
       byte_im = buf.getvalue()

       st.download_button(
         label="⬇️ Download QR as PNG",
         data=byte_im,
         file_name="qr_code.png",
         mime="image/png"
)
