app_code = """
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches

st.set_page_config(page_title="Kreator Świętego Mikołaja", layout="centered")
st.title("🎅 Kreator Świętego Mikołaja")
st.write("Dostosuj swojego Mikołaja za pomocą poniższych opcji!")

# Sidebar - panel boczny z opcjami
st.sidebar.header("Ustawienia Mikołaja")

kolor_ubrania = st.sidebar.color_picker("Kolor ubrania (czapka i płaszcz)", "#D63031")
kolor_wlosow = st.sidebar.color_picker("Kolor włosów", "#FFFFFF")
kolor_brody = st.sidebar.color_picker("Kolor brody", "#F5F6FA")
kolor_worka = st.sidebar.color_picker("Kolor worka na prezenty", "#8B4513")

# Suwak grzeczności wpływający na liczbę prezentów
poziom_grzecznosci = st.sidebar.slider("Jak bardzo byłeś grzeczny w tym roku? (%)", 0, 100, 70)
if poziom_grzecznosci < 20:
    liczba_prezentow = 0
elif poziom_grzecznosci < 50:
    liczba_prezentow = 1
elif poziom_grzecznosci < 80:
    liczba_prezentow = 3
else:
    liczba_prezentow = 5

# Papieros Marlboro
pali_papierosa = st.sidebar.checkbox("Czy Mikołaj pali papierosa Marlboro?", value=True)

# Rysowanie Mikołaja za pomocą Matplotlib
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.axis('off')

# Tło (nocne niebo)
ax.fill_between([-10, 10], -10, 10, color='#2C3E50')

# Worek na prezenty
worek = patches.Ellipse((-4, -3), 4, 5, angle=20, color=kolor_worka, zorder=1)
ax.add_patch(worek)

# Głowa i twarz
twarz = patches.Circle((0, 1), 2.2, color='#FFD3B6', zorder=2)
ax.add_patch(twarz)

# Płaszcz (ciało)
plaszcz = patches.Polygon([[-3, -6], [3, -6], [1.5, -1], [-1.5, -1]], color=kolor_ubrania, zorder=1)
ax.add_patch(plaszcz)
pas = patches.Rectangle(( -2.2, -4), 4.4, 0.6, color='#2D3436', zorder=2)
ax.add_patch(pas)
klamra = patches.Rectangle((-0.6, -4.1), 1.2, 0.8, color='#F1C40F', zorder=3)
ax.add_patch(klamra)

# Włosy
wlosy_lewe = patches.Circle((-1.8, 1.8), 0.9, color=kolor_wlosow, zorder=3)
wlosy_prawe = patches.Circle((1.8, 1.8), 0.9, color=kolor_wlosow, zorder=3)
ax.add_patch(wlosy_lewe)
ax.add_patch(wlosy_prawe)

# Broda
broda_ksztalt = patches.Polygon([[-1.8, 0.2], [1.8, 0.2], [1.2, -3.2], [0, -4.5], [-1.2, -3.2]], color=kolor_brody, zorder=3)
ax.add_patch(broda_ksztalt)

# Oczy
oko_lewe = patches.Circle((-0.7, 1.4), 0.18, color='#2C3E50', zorder=4)
oko_prawe = patches.Circle((0.7, 1.4), 0.18, color='#2C3E50', zorder=4)
ax.add_patch(oko_lewe)
ax.add_patch(oko_prawe)

# Nos
nos = patches.Circle((0, 0.9), 0.35, color='#EA2027', zorder=4)
ax.add_patch(nos)

# Czapka
czapka_dol = patches.Polygon([[-2.1, 2.2], [2.1, 2.2], [1.6, 4.5], [-1.6, 4.5]], color=kolor_ubrania, zorder=3)
czapka_pompon = patches.Circle((0, 4.8), 0.5, color='#FFFFFF', zorder=4)
czapka_futro = patches.Rectangle((-2.2, 2.0), 4.4, 0.5, color='#FFFFFF', zorder=4)
ax.add_patch(czapka_dol)
ax.add_patch(czapka_pompon)
ax.add_patch(czapka_futro)

# Papieros Marlboro
if pali_papierosa:
    # Ustnik i papieros
    papieros_bialy = patches.Rectangle((0.4, 0.2), 1.2, 0.15, angle=10, color='#FFFFFF', zorder=5)
    papieros_filtr = patches.Rectangle((0.2, 0.16), 0.3, 0.15, angle=10, color='#E67E22', zorder=5)
    zar = patches.Circle((1.65, 0.45), 0.08, color='#FF3F34', zorder=6)
    ax.add_patch(papieros_bialy)
    ax.add_patch(papieros_filtr)
    ax.add_patch(zar)
    # Dym
    dym = patches.Ellipse((1.9, 0.7), 0.3, 0.15, color='#BDC3C7', alpha=0.6, zorder=6)
    ax.add_patch(dym)

# Rysowanie prezentów na podstawie stopnia grzeczności
kolory_prezentow = ['#E74C3C', '#3498DB', '#2ECC71', '#9B59B6', '#F1C40F']
for i in range(liczba_prezentow):
    offset_x = -7.5 + (i * 1.5)
    pudelko = patches.Rectangle((offset_x, -8.5), 1.2, 1.2, color=kolory_prezentow[i % len(kolory_prezentow)], zorder=2)
    ax.add_patch(pudelko)
    # Wstążka pozioma
    wstazka_h = patches.Rectangle((offset_x, -8.0), 1.2, 0.2, color='#FFFFFF', zorder=3)
    # Wstążka pionowa
    wstazka_v = patches.Rectangle((offset_x + 0.5, -8.5), 0.2, 1.2, color='#FFFFFF', zorder=3)
    ax.add_patch(wstazka_h)
    ax.add_patch(wstazka_v)

# Wyświetlenie obrazka w Streamlit
st.pyplot(fig)

# Statystyki / teksty informacyjne pod spodem
st.subheader("Podsumowanie:")
if liczba_prezentow == 0:
    st.warning("Mikołaj przynosi tylko rózgę... Popraw swoje zachowanie! 🪵")
else:
    st.success(f"Gratulacje! Otrzymujesz {liczba_prezentow} prezenty/ów! 🎁")
"""

requirements = """
streamlit
matplotlib
"""

with open('app.py', 'w', encoding='utf-8') as f:
    f.write(app_code)

with open('requirements.txt', 'w', encoding='utf-8') as f:
    f.write(requirements)

print("--- PLIK: app.py ---")
print(app_code)
print("--- PLIK: requirements.txt ---")
print(requirements)
