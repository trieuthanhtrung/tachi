import streamlit as st
import google.generativeai as genai
from PIL import Image
import io

# Cấu hình trang web
st.set_page_config(page_title="TAKACHI AI - Nhận diện vật thể", layout="centered")

st.title("📸 TAKACHI AI Camera")
st.subheader("Nhận diện loại ly nước & vật thể")

# Cấu hình Gemini
API_KEY = "AIzaSyBOireMm7Zep80uL9uMjAchlr2jpDUtQjs"  # Thay bằng API Key của bạn
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

# Giao diện mở camera trên điện thoại
img_file = st.camera_input("Quay camera vào vật thể")

if img_file:
    # Hiển thị ảnh vừa chụp
    img = Image.open(img_file)
    
    with st.spinner('Đang phân tích...'):
        try:
            # Gửi ảnh cho Gemini
            prompt = "Đây là loại ly nước gì? Trả lời tên loại ly ngắn gọn bằng tiếng Việt."
            response = model.generate_content([prompt, img])
            
            # Hiển thị kết quả ra màn hình web
            st.success(f"Kết quả: {response.text}")
            
            # Thêm thông tin bổ sung nếu cần
            st.info("💡 Mẹo: Hãy để vật thể ở nơi đủ sáng để có kết quả chính xác nhất.")
        except Exception as e:
            st.error(f"Lỗi kết nối: {e}")

# Chân trang
st.markdown("---")
st.caption("Phát triển bởi TAKACHI Tech Team")
