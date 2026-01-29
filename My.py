!pip install streamlit google-generativeai pyngrok -q

from pyngrok import ngrok

ngrok.set_auth_token("36WMjswjTdDvoYEPmosls4MTITl_6nf4T6jHYFVd2tViSKyhs")
print("Ngrok token OK.")

%%writefile app.py
import streamlit as st
from typing import List, Dict
import google.generativeai as genai

# ======================
# 1. Data dummy gizi anak (30 item)
# ======================

DUMMY_GIZI_ANAK: List[Dict] = [
    {"id":1,"kategori_umur":"1-3","tujuan":["berat_normal","picky_eater"],"nama_menu":"Bubur ayam sayur lembut","kalori":220,"protein_g":10,"catatan":"Tekstur lembut cocok untuk usia kecil."},
    {"id":2,"kategori_umur":"1-3","tujuan":["berat_naik"],"nama_menu":"Bubur kacang hijau santan encer","kalori":250,"protein_g":9,"catatan":"Energi cukup tinggi, santan jangan terlalu pekat."},
    {"id":3,"kategori_umur":"1-3","tujuan":["berat_normal"],"nama_menu":"Puree labu kuning + telur","kalori":200,"protein_g":8,"catatan":"Sumber beta-karoten dan protein."},
    {"id":4,"kategori_umur":"1-3","tujuan":["picky_eater"],"nama_menu":"Nugget ayam homemade kukus","kalori":230,"protein_g":11,"catatan":"Bentuk menarik meningkatkan selera makan."},
    {"id":5,"kategori_umur":"1-3","tujuan":["berat_naik"],"nama_menu":"Kentang tumbuk keju","kalori":260,"protein_g":7,"catatan":"Energi padat, jangan berlebihan."},
    {"id":6,"kategori_umur":"4-6","tujuan":["berat_normal"],"nama_menu":"Nasi tim ayam wortel brokoli","kalori":280,"protein_g":12,"catatan":"Menu seimbang karbohidrat-protein-sayur."},
    {"id":7,"kategori_umur":"4-6","tujuan":["picky_eater"],"nama_menu":"Omelet sayur mini","kalori":210,"protein_g":10,"catatan":"Sayur dicacah halus untuk anak pemilih."},
    {"id":8,"kategori_umur":"4-6","tujuan":["berat_naik"],"nama_menu":"Roti gandum selai kacang tipis","kalori":240,"protein_g":9,"catatan":"Perhatikan alergi kacang."},
    {"id":9,"kategori_umur":"4-6","tujuan":["berat_normal"],"nama_menu":"Sup makaroni ayam sayur","kalori":260,"protein_g":11,"catatan":"Cocok makan siang."},
    {"id":10,"kategori_umur":"4-6","tujuan":["picky_eater"],"nama_menu":"Sate buah yogurt","kalori":180,"protein_g":5,"catatan":"Cara menyenangkan mengenalkan buah."},
    {"id":11,"kategori_umur":"7-9","tujuan":["berat_normal"],"nama_menu":"Nasi ayam panggang + sayur tumis","kalori":350,"protein_g":18,"catatan":"Menu umum keluarga."},
    {"id":12,"kategori_umur":"7-9","tujuan":["berat_naik"],"nama_menu":"Smoothie pisang susu oat","kalori":300,"protein_g":10,"catatan":"Energi tinggi untuk sarapan."},
    {"id":13,"kategori_umur":"7-9","tujuan":["picky_eater"],"nama_menu":"Onigiri ikan suwir","kalori":230,"protein_g":9,"catatan":"Cocok untuk bekal sekolah."},
    {"id":14,"kategori_umur":"7-9","tujuan":["berat_normal"],"nama_menu":"Pasta bolognese","kalori":340,"protein_g":16,"catatan":"Protein cukup, karbo seimbang."},
    {"id":15,"kategori_umur":"7-9","tujuan":["berat_turun"],"nama_menu":"Nasi merah ikan bakar lalap rebus","kalori":300,"protein_g":17,"catatan":"Serat dan protein tinggi."},
    {"id":16,"kategori_umur":"10-12","tujuan":["berat_normal"],"nama_menu":"Ayam panggang + salad + nasi","kalori":360,"protein_g":20,"catatan":"Menu lengkap untuk anak aktif."},
    {"id":17,"kategori_umur":"10-12","tujuan":["berat_naik"],"nama_menu":"Roti telur keju + susu","kalori":380,"protein_g":18,"catatan":"Naikkan nafsu makan."},
    {"id":18,"kategori_umur":"10-12","tujuan":["picky_eater"],"nama_menu":"Pizza roti tawar ayam sayur","kalori":320,"protein_g":14,"catatan":"Topping bisa disesuaikan."},
    {"id":19,"kategori_umur":"10-12","tujuan":["berat_turun"],"nama_menu":"Sup bening ayam sayur","kalori":280,"protein_g":16,"catatan":"Rendah kalori."},
    {"id":20,"kategori_umur":"10-12","tujuan":["berat_normal"],"nama_menu":"Nasi telur dadar sayur","kalori":330,"protein_g":15,"catatan":"Menu rumahan sederhana."},
    {"id":21,"kategori_umur":"1-3","tujuan":["berat_normal"],"nama_menu":"Bubur beras merah ikan halus","kalori":230,"protein_g":9,"catatan":"Tekstur lembut."},
    {"id":22,"kategori_umur":"4-6","tujuan":["berat_naik"],"nama_menu":"Puding susu buah","kalori":220,"protein_g":7,"catatan":"Camilan manis sehat."},
    {"id":23,"kategori_umur":"7-9","tujuan":["berat_normal"],"nama_menu":"Sandwich tuna mayo tipis","kalori":260,"protein_g":12,"catatan":"Protein berkualitas."},
    {"id":24,"kategori_umur":"10-12","tujuan":["picky_eater"],"nama_menu":"Wrap ayam sayur","kalori":320,"protein_g":17,"catatan":"Bisa dibuat bersama anak."},
    {"id":25,"kategori_umur":"4-6","tujuan":["berat_turun"],"nama_menu":"Nasi ikan kukus bayam","kalori":260,"protein_g":13,"catatan":"Minim minyak."},
    {"id":26,"kategori_umur":"1-3","tujuan":["berat_naik"],"nama_menu":"Yogurt full fat + buah lumat","kalori":190,"protein_g":6,"catatan":"Perhatikan alergi susu."},
    {"id":27,"kategori_umur":"7-9","tujuan":["berat_naik"],"nama_menu":"Nasi rendang daging tanpa lemak","kalori":380,"protein_g":20,"catatan":"Energi tinggi."},
    {"id":28,"kategori_umur":"10-12","tujuan":["berat_normal"],"nama_menu":"Mi kuah homemade telur sawi","kalori":320,"protein_g":14,"catatan":"Alternatif mi instan."},
    {"id":29,"kategori_umur":"4-6","tujuan":["picky_eater"],"nama_menu":"Nasi kepal warna-warni","kalori":230,"protein_g":6,"catatan":"Menggunakan pewarna sayur alami."},
    {"id":30,"kategori_umur":"1-3","tujuan":["berat_normal"],"nama_menu":"Sup krim jagung lembut","kalori":210,"protein_g":6,"catatan":"Cocok untuk GTM ringan."},
]

# ======================
# 2. Utilitas data
# ======================

def cocok_umur(kategori_umur: str, usia: int) -> bool:
    try:
        low, high = map(int, kategori_umur.split("-"))
        return low <= usia <= high
    except Exception:
        return False

def filter_data(usia: int, tujuan: str, limit: int = 5):
    hasil = [d for d in DUMMY_GIZI_ANAK if cocok_umur(d["kategori_umur"], usia) and tujuan in d["tujuan"]]
    if len(hasil) < limit:
        tambahan = [d for d in DUMMY_GIZI_ANAK if cocok_umur(d["kategori_umur"], usia) and d not in hasil]
        hasil.extend(tambahan)
    return hasil[:limit]

def ringkas_data(menu_list):
    if not menu_list:
        return "Tidak ada menu yang cocok di data dummy."
    return "\n".join(
        f"- {m['nama_menu']} (umur {m['kategori_umur']} th, tujuan {', '.join(m['tujuan'])}, "
        f"{m['kalori']} kkal, {m['protein_g']} g protein). Catatan: {m['catatan']}"
        for m in menu_list
    )

# ======================
# 3. Fungsi panggil Gemini
# ======================

def generate_with_gemini(api_key: str, model_name: str, system_prompt: str, history: list, user_msg: str) -> str:
    # history: list of {"role": "user"/"assistant", "content": "..."}
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(model_name)

    # Gabungkan system prompt + riwayat percakapan + pertanyaan terbaru
    convo_text = system_prompt + "\n\nRiwayat percakapan:\n"
    for msg in history:
        role = "User" if msg["role"] == "user" else "Asisten"
        convo_text += f"{role}: {msg['content']}\n"
    convo_text += f"User: {user_msg}\nAsisten:"

    response = model.generate_content(convo_text)
    return response.text

# ======================
# 4. Streamlit UI
# ======================

st.set_page_config(page_title="Chatbot Gizi Anak (Gemini)", page_icon="🍎")

st.title("🍎 NutriCare – Chatbot Gizi Anak (Gemini API)")

st.markdown(
    """
Chatbot ini menggunakan **Gemini (Google AI Studio API)** untuk menjawab pertanyaan seputar gizi anak
dan memberikan rekomendasi menu berdasarkan usia dan tujuan gizi.

> Catatan: ini hanya simulasi edukasi, bukan pengganti konsultasi dokter/ahli gizi.
"""
)

st.sidebar.header("⚙️ Pengaturan & Profil")

gemini_api_key = st.sidebar.text_input(
    "Gemini API Key (Google AI Studio)",
    type="password",
    help="Dapatkan dari Google AI Studio."
)

model_name = st.sidebar.text_input(
    "Nama model Gemini",
    value="gemini-1.5-flash"
)

usia_anak = st.sidebar.number_input("Usia anak (tahun)", min_value=1, max_value=12, value=5)

tujuan_gizi = st.sidebar.selectbox(
    "Tujuan gizi",
    ["berat_normal", "berat_naik", "berat_turun", "picky_eater"],
    format_func=lambda x: {
        "berat_normal": "Mempertahankan berat badan normal",
        "berat_naik": "Menaikkan berat badan",
        "berat_turun": "Mengontrol/menurunkan berat badan",
        "picky_eater": "Mengatasi anak pemilih (picky eater)",
    }[x]
)

gaya_bahasa = st.sidebar.selectbox("Gaya bahasa chatbot", ["Formal", "Santai"])

alergi = st.sidebar.text_area(
    "Alergi/pantangan (opsional)",
    placeholder="Misal: alergi susu sapi, alergi kacang, tidak boleh gluten, dll."
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# tampilkan riwayat
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Tanyakan sesuatu tentang gizi anak...")

if user_input:
    # simpan & tampilkan pesan user
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # siapkan konteks data dummy
    rekom = filter_data(usia_anak, tujuan_gizi, limit=5)
    ringkasan_menu = ringkas_data(rekom)

    if gaya_bahasa == "Formal":
        instruksi_gaya = "Gunakan bahasa Indonesia yang formal, jelas, dan sopan."
    else:
        instruksi_gaya = "Gunakan bahasa Indonesia yang santai, namun tetap sopan dan mudah dipahami."

    system_prompt = f"""
Anda adalah asisten gizi anak bernama NutriCare.
Tugas Anda: membantu orang tua memahami gizi anak usia 1–12 tahun dan memberi contoh menu harian.

{instruksi_gaya}

Profil anak:
- Usia: {usia_anak} tahun
- Tujuan gizi: {tujuan_gizi}
- Alergi/pantangan: {alergi if alergi else "tidak ada informasi khusus"}

Berikut ringkasan beberapa menu dari basis data internal:

{ringkasan_menu}

Panduan:
- Jawab pertanyaan dengan singkat, jelas, dan relevan.
- Gunakan contoh menu di atas bila cocok, atau buat menu baru yang mirip.
- Jelaskan garis besar alasan gizi (karbohidrat, protein, sayur, dll).
- Jangan memberikan diagnosis medis atau dosis obat.
- Akhiri jawaban dengan saran halus untuk konsultasi ke dokter/ahli gizi jika ada masalah serius.
"""

    if not gemini_api_key:
        # tanpa API key, tampilkan pesan statis
        jawaban = (
            "Anda belum mengisi Gemini API Key di sidebar.\n\n"
            "Sebagai contoh, berdasarkan profil anak dan data dummy, salah satu menu yang bisa dicoba adalah:\n\n"
            f"{ringkasan_menu.splitlines()[0] if ringkasan_menu else '- (data dummy kosong)'}\n\n"
            "Untuk jawaban dinamis dari model Gemini, silakan isi API key terlebih dahulu."
        )
    else:
        try:
            jawaban = generate_with_gemini(
                api_key=gemini_api_key,
                model_name=model_name,
                system_prompt=system_prompt,
                history=st.session_state.chat_history,
                user_msg=user_input,
            )
        except Exception as e:
            jawaban = f"Terjadi error saat memanggil API Gemini: {e}"

    st.session_state.chat_history.append({"role": "assistant", "content": jawaban})
    with st.chat_message("assistant"):
        st.write(jawaban)

# Matikan streamlit lama (kalau ada)
!pkill streamlit 2>/dev/null

# Jalankan streamlit di background
!streamlit run app.py &>/dev/null &

# Buat tunnel ngrok ke port 8501
from pyngrok import ngrok
public_url = ngrok.connect(8501)
public_url
