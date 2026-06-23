import streamlit as st
import google.generativeai as genai

# 1. Judul Aplikasi di Web
st.title("🎨 Pembuat Latar Belakang Zoom")
st.write("Rancang parameter latar belakang Zoom Anda, dan AI akan meramu prompt terbaik!")

# 2. Mengambil API Key Gemini secara aman dari server Streamlit
if "GEMINI_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
else:
    st.error("API Key belum dipasang di pengaturan Streamlit Cloud!")

# 3. Membuat Formulir Pilihan Parameter
st.subheader("📋 Pilihan Desain")

tema = st.text_input("1. Tema Latar Belakang (Contoh: Ruang Kerja Minimalis, Perpustakaan):")

corak = st.selectbox("2. Pilihan Corak:", 
                     ["tidak diatur, terserah", "Polos", "Geometris Organik", "Monoline / Seni Garis Tunggal", "Garis Topografi & Lanskap Alami", "Siluet Dedaunan Tropis", "Ekosistem Mikro"])

tekstur = st.selectbox("3. Pilihan Tekstur:", 
                       ["tidak diatur, terserah", "Lembut", "Kertas Daur Ulang", "Kain Kanvas / Linen Halus", "Cat Air Berpori", "Semen Ekspos Halus", "Efek Cahaya Melalui Celah Daun"])

style = st.selectbox("4. Pilihan Style:", 
                     ["tidak diatur, terserah", "Clay", "Karikatur", "Kartun", "Modern", "Watercolor", "Paper Cut-Out", "Line Art Minimalis", "Pop Art", "Flat Design"])

layout = st.selectbox("5. Tata Letak & Komposisi:", 
                      ["tidak diatur, terserah", "Asimetris (Kiri/Kanan)", "Bingkai (Framing)"])

lighting = st.selectbox("6. Pencahayaan & Suasana:", 
                        ["tidak diatur, terserah", "Golden Hour / Sunset Glow", "Studio Mist / Foggy", "Biophilic Light"])

nama = st.text_input("7. Label Nama (Boleh dikosongkan):")
instansi = st.text_input("8. Label Instansi (Boleh dikosongkan):")

typography = st.selectbox("9. Tipografi Label Nama:", 
                          ["tidak diatur, terserah", "Minimalis & Sleek", "Klasik & Formal", "Rustic / Kayu"])

perspective = st.selectbox("10. Sudut Pandang Kamera:", 
                           ["tidak diatur, terserah", "Flat 2D / Frontal", "Low Angle / Looking Up", "Blended Blur (Bokeh)"])

palette = st.selectbox("11. Kombinasi Warna Khusus:", 
                       ["tidak diatur, terserah", "Sage Green & Earthy Pastel", "Ocean Breeze Pastel", "Warm Terracotta Pastel"])

# 4. Tombol Proses
if st.button("✨ Ambil Prompt Gambar"):
    if not tema:
        st.warning("Mohon isi 'Tema Latar Belakang' dulu!")
    else:
        with st.spinner("AI sedang meracik prompt... Mohon tunggu..."):
            try:
                # Perintah untuk AI Gemini
                instruksi_ke_ai = f"""
                Buatkan 2 variasi prompt gambar latar belakang Zoom berkualitas tinggi (rasio 16:9) dalam bahasa Inggris berdasarkan parameter berikut:
                - Tema: {tema}
                - Corak: {corak}
                - Tekstur: {tekstur}
                - Style: {style}
                - Tata Letak: {layout}
                - Pencahayaan: {lighting}
                - Nama di Label: {nama if nama else 'Tidak ada'}
                - Instansi di Label: {instansi if instansi else 'Tidak ada'}
                - Tipografi: {typography}
                - Kamera: {perspective}
                - Warna: {palette}

                Berikan hasil prompt bahasa Inggris siap salin yang diakhiri dengan '--ar 16:9'.
                """

                # Panggil model Gemini
                model = genai.GenerativeModel("gemini-2.5-flash")
                response = model.generate_content(instruksi_ke_ai)
                
                # Tampilkan hasil di web
                st.success("🎉 Prompt Berhasil Dibuat!")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Terjadi kesalahan: {e}")
