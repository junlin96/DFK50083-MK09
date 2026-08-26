import streamlit as st

# =========================================================
# DFK50083 - Aktiviti MK09
# Kalkulator BMI Klinik (Pengendalian Pengecualian)
# =========================================================

st.title("Kalkulator BMI Klinik")

st.write("Sila masukkan berat dan tinggi pesakit untuk mengira BMI.")

# --- Input Berat & Tinggi (guna text_input supaya ValueError boleh berlaku) ---
berat_input = st.text_input("Berat (kg)", value="")
tinggi_input = st.text_input("Tinggi (meter)", value="")

if st.button("Kira BMI"):
    try:
        # Menukar input teks kepada nombor perpuluhan
        berat = float(berat_input)
        tinggi = float(tinggi_input)

        # Pengiraan BMI - berpotensi ZeroDivisionError jika tinggi = 0.0
        bmi = berat / (tinggi * tinggi)

    except ValueError:
        st.error("Ralat: Sila masukkan nilai nombor yang sah untuk Berat dan Tinggi (bukan huruf/abjad).")

    except ZeroDivisionError:
        st.error("Ralat: Tinggi tidak boleh bernilai 0.0. Sila masukkan nilai tinggi yang betul.")

    except Exception as e:
        st.error(f"Ralat tidak dijangka telah berlaku: {e}")

    else:
        # Dilaksanakan hanya jika TIADA ralat berlaku dalam blok try
        st.success(f"BMI pesakit ialah: {bmi:.2f}")

    finally:
        # Sentiasa dilaksanakan tidak kira berjaya atau gagal
        st.info("Sistem selesai memproses permintaan anda.")

st.markdown("---")

# --- Bahagian Fail I/O: Simulasi FileNotFoundError ---
st.subheader("Rekod Pesakit Lama")

if st.button("Papar Rekod Lama"):
    try:
        with open("rekod_pesakit.txt", "r") as fail_rekod:
            kandungan = fail_rekod.read()
            st.text(kandungan)

    except FileNotFoundError:
        st.warning("Fail rekod belum diwujudkan.")
