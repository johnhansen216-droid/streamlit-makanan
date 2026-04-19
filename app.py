import streamlit as st

st.title("🍽️ Sistem Rekomendasi Makanan Sederhana Ala Johan Cik")
st.write("Sistem Cerdas berbasis IF-ELSE")

# Input user
budget = st.selectbox(
    "Pilih Budget Kamu:",
    ["< 20 ribu", "20 - 50 ribu", "> 50 ribu"]
)

kondisi = st.selectbox(
    "Lagi pengen apa?",
    ["Lagi lapar banget", "Santai / nongkrong", "Mau yang sehat"]
)

# Tombol
if st.button("Dapatkan Rekomendasi"):

    # Logika IF-ELSE
    if budget == "< 20 ribu":
        if kondisi == "Lagi lapar banget":
            hasil = "Nasi goreng / mie instan + telur 🍜"
        elif kondisi == "Santai / nongkrong":
            hasil = "Gorengan + es teh ☕"
        else:
            hasil = "Gado-gado / pecel 🥗"

    elif budget == "20 - 50 ribu":
        if kondisi == "Lagi lapar banget":
            hasil = "Ayam geprek + nasi 🍗"
        elif kondisi == "Santai / nongkrong":
            hasil = "Cafe: kopi + roti bakar ☕🍞"
        else:
            hasil = "Salad / rice bowl sehat 🥗"

    else:
        if kondisi == "Lagi lapar banget":
            hasil = "All you can eat / steak 🥩"
        elif kondisi == "Santai / nongkrong":
            hasil = "Cafe estetik / dessert 🍰"
        else:
            hasil = "Healthy food (salmon, avocado) 🥑"

    st.success(f"Rekomendasi untuk kamu: {hasil}")