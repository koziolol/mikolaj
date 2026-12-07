import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# -----------------------------------
# KONFIGURACJA APLIKACJI
# -----------------------------------

st.set_page_config(
    page_title="Kartka Świąteczna",
    page_icon="🎅",
    layout="wide"
)

# Nagłówek aplikacji
st.title("🎄 Witam w aplikacji do tworzenia kartki świątecznej 🎄")

st.write("Stwórz własną, wyjątkową kartkę świąteczną!")

st.divider()

# -----------------------------------
# DANE OD UŻYTKOWNIKA
# -----------------------------------

st.subheader("🎁 Personalizacja kartki")

imie = st.text_input(
    "Podaj swoje imię:",
    placeholder="Wpisz swoje imię..."
)

kolor_tla = st.selectbox(
    "Wybierz kolor tła:",
    ["Jasnoniebieski", "Granatowy", "Różowy",
     "Fioletowy", "Zielony", "Biały"]
)

liczba_prezentow = st.number_input(
    "Ile prezentów ma mieć Mikołaj?",
    min_value=1,
    max_value=10,
    value=3,
    step=1
)

# Słownik kolorów tła
kolory = {
    "Jasnoniebieski": "#A6D9F0",
    "Granatowy": "#243B64",
    "Różowy": "#F5C6D6",
    "Fioletowy": "#B9A0D5",
    "Zielony": "#A8D5A2",
    "Biały": "#FFFFFF"
}

wybrany_kolor = kolory[kolor_tla]

# -----------------------------------
# SPERSONALIZOWANE ŻYCZENIA
# -----------------------------------

if imie.strip():
    st.markdown(
        f"## 🎅 Wesołych Świąt, {imie.strip()}!"
    )
    st.success(
        f"Życzymy Ci, {imie.strip()}, dużo zdrowia, "
        "szczęścia, radości, spełnienia marzeń "
        "oraz magicznych chwil w gronie najbliższych! 🎄"
    )
else:
    st.markdown("## 🎅 Wesołych Świąt!")
    st.info("Wpisz swoje imię, aby otrzymać spersonalizowane życzenia!")

st.divider()

# -----------------------------------
# FUNKCJE RYSUJĄCE
# -----------------------------------

# Funkcja rysująca koło
def kolo(ax, x, y, r, kolor, obrys='black', grubosc=1):
    figura = patches.Circle(
        (x, y), r,
        facecolor=kolor,
        edgecolor=obrys,
        linewidth=grubosc
    )
    ax.add_patch(figura)


# Funkcja rysująca prostokąt
def prostokat(ax, x, y, szer, wys, kolor):
    figura = patches.Rectangle(
        (x, y), szer, wys,
        facecolor=kolor,
        edgecolor='black',
        linewidth=1
    )
    ax.add_patch(figura)


# Funkcja rysująca trójkąt
def trojkat(ax, punkty, kolor):
    figura = patches.Polygon(
        punkty,
        closed=True,
        facecolor=kolor,
        edgecolor='black',
        linewidth=1
    )
    ax.add_patch(figura)


# -----------------------------------
# FUNKCJA RYSUJĄCA CHOINKĘ
# -----------------------------------

def choinka(ax, x, y, rozmiar):

    # Pień drzewa
    prostokat(
        ax, x - 1, y,
        2, rozmiar * 0.4,
        '#754321'
    )

    # Trzy poziomy gałęzi
    for i in range(3):

        wysokosc = y + rozmiar * 0.25 + i * rozmiar * 0.28
        szerokosc = rozmiar * (0.55 - i * 0.12)

        trojkat(ax, [
            (x - szerokosc, wysokosc),
            (x, wysokosc + rozmiar * 0.55),
            (x + szerokosc, wysokosc)
        ], '#176B38')

    # Bombki
    for i in range(5):

        bx = x + random.uniform(
            -rozmiar * 0.4,
            rozmiar * 0.4
        )

        by = y + random.uniform(
            rozmiar * 0.5,
            rozmiar * 1.3
        )

        kolo(
            ax, bx, by, 0.6,
            random.choice(['red', 'gold', 'blue'])
        )

    # Gwiazda na czubku
    ax.scatter(
        x, y + rozmiar * 1.65,
        marker='*',
        s=150,
        color='gold'
    )


# -----------------------------------
# GŁÓWNA FUNKCJA RYSUJĄCA MIKOŁAJA
# -----------------------------------

def rysuj_mikolaja(kolor_tla, liczba_prezentow):

    random.seed(10)

    fig, ax = plt.subplots(figsize=(12, 9))

    ax.set_xlim(0, 100)
    ax.set_ylim(0, 80)
    ax.set_aspect('equal')
    ax.axis('off')

    # Kolory
    czerwony = '#D71920'
    bialy = '#FFFFFF'
    skora = '#F2B98B'
    czarny = '#222222'

    # -----------------------------------
    # 1. TŁO
    # -----------------------------------

    prostokat(ax, 0, 0, 100, 80, kolor_tla)

    # Śnieg na ziemi
    prostokat(ax, 0, 0, 100, 17, '#F5FCFF')

    # Gwiazdki na niebie
    for i in range(35):

        x = random.randint(2, 98)
        y = random.randint(35, 78)

        kolo(ax, x, y, 0.3, 'white', 'white')

    # Księżyc
    kolo(ax, 85, 68, 5, '#FFF3B0', '#FFF3B0')

    # -----------------------------------
    # 2. DOMEK MIKOŁAJA
    # -----------------------------------

    # Ściany domu
    prostokat(ax, 5, 17, 25, 19, '#C98252')

    # Dach
    trojkat(ax, [
        (2, 36),
        (17.5, 51),
        (33, 36)
    ], '#8B2525')

    # Komin
    prostokat(ax, 24, 42, 4, 9, '#743B32')

    # Drzwi
    prostokat(ax, 14, 17, 8, 14, '#713B25')
    kolo(ax, 20, 23, 0.5, '#FFD700')

    # Okna
    for x in [8, 23]:

        prostokat(ax, x, 25, 5, 6, '#FFE68A')
        prostokat(ax, x + 2, 25, 1, 6, '#A65B36')
        prostokat(ax, x, 27.5, 5, 1, '#A65B36')

    # -----------------------------------
    # 3. CHOINKI
    # -----------------------------------

    choinka(ax, 42, 15, 9)
    choinka(ax, 94, 15, 10)
    choinka(ax, 3, 15, 7)

    # -----------------------------------
    # 4. WOREK Z PREZENTAMI
    # -----------------------------------

    # Worek
    kolo(ax, 76, 26, 9, '#9C572F')
    kolo(ax, 76, 26, 8, '#B86B35')

    # Wiązanie worka
    trojkat(ax, [
        (70, 33),
        (82, 33),
        (76, 37)
    ], '#D9A441')

    # Rysowanie prezentów według liczby podanej przez użytkownika
    for i in range(int(liczba_prezentow)):

        x = 70 + (i % 5) * 2.2
        y = 33 + (i // 5) * 2.2

        # Kolor prezentu
        kolory_prezentow = [
            '#E51D36',
            '#FFD447',
            '#2878B5',
            '#8B45A5',
            '#36A66A'
        ]

        kolor = kolory_prezentow[i % len(kolory_prezentow)]

        prostokat(ax, x, y, 2, 3, kolor)

        # Wstążka
        prostokat(ax, x + 0.8, y, 0.4, 3, 'gold')

    # -----------------------------------
    # 5. ŚWIĘTY MIKOŁAJ
    # -----------------------------------

    # Nogi
    kolo(ax, 46, 16, 3, czarny)
    kolo(ax, 58, 16, 3, czarny)

    # Czerwony strój
    figura = patches.Ellipse(
        (52, 29), 22, 27,
        facecolor=czerwony,
        edgecolor='black',
        linewidth=1.5
    )
    ax.add_patch(figura)

    # Biały pas na dole stroju
    prostokat(ax, 42, 18, 20, 3, 'white')

    # Czarny pasek
    prostokat(ax, 42, 28, 20, 3, czarny)

    # Złota klamra
    prostokat(ax, 50, 27.5, 4, 4, '#FFD700')
    prostokat(ax, 51, 28.5, 2, 2, czarny)

    # Ręce
    kolo(ax, 40, 31, 4, czerwony)
    kolo(ax, 64, 31, 4, czerwony)

    # Białe mankiety
    kolo(ax, 38, 29, 2, 'white')
    kolo(ax, 66, 29, 2, 'white')

    # Dłonie
    kolo(ax, 37, 26, 2.5, skora)
    kolo(ax, 67, 26, 2.5, skora)

    # Głowa
    kolo(ax, 52, 51, 10, skora)

    # Uszy
    kolo(ax, 42.5, 50, 2, skora)
    kolo(ax, 61.5, 50, 2, skora)

    # Broda
    kolo(ax, 52, 43, 8, 'white')
    kolo(ax, 46, 46, 5, 'white')
    kolo(ax, 58, 46, 5, 'white')

    trojkat(ax, [
        (44, 46),
        (60, 46),
        (52, 33)
    ], 'white')

    # Wąsy
    kolo(ax, 48, 47, 3, 'white')
    kolo(ax, 56, 47, 3, 'white')

    # Nos
    kolo(ax, 52, 49, 1.5, '#E87965')

    # Oczy
    kolo(ax, 48, 53, 1, 'black')
    kolo(ax, 56, 53, 1, 'black')

    # Brwi
    ax.plot([46, 50], [55, 56], color='white', linewidth=3)
    ax.plot([54, 58], [56, 55], color='white', linewidth=3)

    # Czapka
    trojkat(ax, [
        (42, 58),
        (62, 58),
        (58, 72)
    ], czerwony)

    # Pompon
    kolo(ax, 58, 72, 2.5, 'white')

    # Biały pasek czapki
    figura = patches.Ellipse(
        (52, 58), 21, 4,
        facecolor='white',
        edgecolor='black',
        linewidth=1
    )
    ax.add_patch(figura)

    # -----------------------------------
    # 6. PŁATKI ŚNIEGU
    # -----------------------------------

    for i in range(90):

        x = random.uniform(1, 99)
        y = random.uniform(5, 79)

        rozmiar = random.uniform(0.15, 0.65)

        if y > 55:
            kolor_sniegu = 'white'
        else:
            kolor_sniegu = '#D8F4FF'

        kolo(
            ax, x, y, rozmiar,
            kolor_sniegu, kolor_sniegu, 0.3
        )

    # -----------------------------------
    # 7. NAPIS NA KARTCE
    # -----------------------------------

    ax.text(
        52, 77,
        'WESOŁYCH ŚWIĄT!',
        fontsize=20,
        color='#B30000',
        weight='bold',
        ha='center',
        va='center',
        bbox=dict(
            facecolor='white',
            edgecolor='gold',
            boxstyle='round,pad=0.5'
        )
    )

    ax.text(
        52, 5,
        'Ho Ho Ho! Merry Christmas!',
        fontsize=12,
        color='#B30000',
        weight='bold',
        ha='center'
    )

    # Zwrócenie gotowego rysunku
    return fig


# -----------------------------------
# 8. WYŚWIETLENIE KARTKI W STREAMLIT
# -----------------------------------

st.subheader("🎅 Twoja świąteczna kartka")

# Wywołanie funkcji rysującej
fig = rysuj_mikolaja(
    wybrany_kolor,
    liczba_prezentow
)

# Wyświetlenie rysunku w aplikacji
st.pyplot(fig)

# Zwolnienie pamięci
plt.close(fig)

