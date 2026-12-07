import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# ==========================================
# 1. USTAWIENIA STREAMLIT
# ==========================================

st.set_page_config(
    page_title="Świąteczna ulica",
    page_icon="🎅",
    layout="wide"
)

st.title("🎅 Święty Mikołaj – Magiczne Święta")
st.write("Witaj w świątecznym świecie! Zobacz magiczną ulicę pełną śniegu, choinek i prezentów.")

# ==========================================
# 2. FUNKCJE POMOCNICZE
# ==========================================

def kolo(ax, x, y, r, kolor):
    figura = patches.Circle(
        (x, y), r,
        facecolor=kolor,
        edgecolor="black",
        linewidth=1
    )
    ax.add_patch(figura)


def elipsa(ax, x, y, szer, wys, kolor):
    figura = patches.Ellipse(
        (x, y), szer, wys,
        facecolor=kolor,
        edgecolor="black",
        linewidth=1.5
    )
    ax.add_patch(figura)


def prostokat(ax, x, y, szer, wys, kolor):
    figura = patches.Rectangle(
        (x, y), szer, wys,
        facecolor=kolor,
        edgecolor="black",
        linewidth=1
    )
    ax.add_patch(figura)


def gwiazdka(ax, x, y, rozmiar, kolor="gold"):
    ax.scatter(x, y, marker="*", s=rozmiar, color=kolor)


# ==========================================
# 3. FUNKCJA RYSUJĄCA DOMEK
# ==========================================

def domek(ax, x, y, rozmiar, kolor):

    prostokat(ax, x, y, rozmiar, rozmiar * 0.9, kolor)

    dach = patches.Polygon(
        [
            (x - 0.15 * rozmiar, y + 0.9 * rozmiar),
            (x + 0.5 * rozmiar, y + 1.6 * rozmiar),
            (x + 1.15 * rozmiar, y + 0.9 * rozmiar)
        ],
        facecolor="darkred",
        edgecolor="black",
        linewidth=2
    )
    ax.add_patch(dach)

    prostokat(
        ax, x + 0.7 * rozmiar,
        y + 1.25 * rozmiar,
        0.18 * rozmiar,
        0.55 * rozmiar,
        "brown"
    )

    prostokat(
        ax, x + 0.38 * rozmiar, y,
        0.25 * rozmiar, 0.5 * rozmiar,
        "saddlebrown"
    )

    for przesuniecie in [0.12, 0.68]:
        prostokat(
            ax,
            x + przesuniecie * rozmiar,
            y + 0.45 * rozmiar,
            0.2 * rozmiar,
            0.22 * rozmiar,
            "yellow"
        )

    ax.plot(
        [x - 0.1 * rozmiar, x + 0.5 * rozmiar,
         x + 1.1 * rozmiar],
        [y + 0.95 * rozmiar, y + 1.65 * rozmiar,
         y + 0.95 * rozmiar],
        color="white",
        linewidth=5
    )


# ==========================================
# 4. FUNKCJA RYSUJĄCA RENIFERA
# ==========================================

def renifer(ax, x, y, skala=1):

    elipsa(ax, x, y, 1.1 * skala, 0.45 * skala, "saddlebrown")

    kolo(ax, x + 0.55 * skala, y + 0.3 * skala, 0.22 * skala, "peru")
    kolo(ax, x + 0.75 * skala, y + 0.27 * skala, 0.07 * skala, "red")
    kolo(ax, x + 0.6 * skala, y + 0.38 * skala, 0.035 * skala, "black")

    for przesuniecie in [-0.3, 0.2]:
        ax.plot(
            [x + przesuniecie * skala, x + przesuniecie * skala],
            [y - 0.15 * skala, y - 0.55 * skala],
            color="black",
            linewidth=3
        )

    ax.plot(
        [x + 0.55 * skala, x + 0.4 * skala, x + 0.35 * skala],
        [y + 0.48 * skala, y + 0.75 * skala, y + 0.85 * skala],
        color="black",
        linewidth=2
    )

    ax.plot(
        [x + 0.4 * skala, x + 0.25 * skala],
        [y + 0.65 * skala, y + 0.68 * skala],
        color="black",
        linewidth=2
    )


# ==========================================
# 5. FUNKCJA TWORZĄCA CAŁY RYSUNEK
# ==========================================

def rysuj_swieta():

    fig, ax = plt.subplots(figsize=(16, 10))

    ax.set_facecolor("#10294d")
    fig.patch.set_facecolor("#10294d")

    # Śnieg na ziemi
    prostokat(ax, -1, -0.5, 22, 2, "white")

    # Gwiazdy
    random.seed(10)

    for i in range(70):
        x = random.uniform(0, 20)
        y = random.uniform(5, 12)
        rozmiar = random.randint(10, 40)
        gwiazdka(ax, x, y, rozmiar, "white")

    # Padający śnieg
    for i in range(100):
        x = random.uniform(0, 20)
        y = random.uniform(0, 12)
        ax.scatter(x, y, s=12, color="white", alpha=0.7)

    # ==========================================
    # CHOINKI
    # ==========================================

    for x in [1, 3, 17, 19]:

        prostokat(ax, x - 0.15, 0.8, 0.3, 0.8, "saddlebrown")

        for j in range(3):

            trojkat = patches.Polygon(
                [
                    (x - 1 + j * 0.15, 1.3 + j * 0.9),
                    (x + 1 - j * 0.15, 1.3 + j * 0.9),
                    (x, 3.3 + j * 0.9)
                ],
                facecolor="forestgreen",
                edgecolor="black"
            )

            ax.add_patch(trojkat)

        kolo(ax, x - 0.3, 2.2, 0.1, "red")
        kolo(ax, x + 0.3, 2.7, 0.1, "gold")

    # ==========================================
    # DOMKI
    # ==========================================

    domki = [
        (0.5, 1.5, 1.5, "lightblue"),
        (2.5, 1.5, 1.3, "pink"),
        (16.5, 1.5, 1.5, "lightyellow"),
        (18.2, 1.5, 1.2, "lightblue")
    ]

    for x, y, rozmiar, kolor in domki:
        domek(ax, x, y, rozmiar, kolor)

    # ==========================================
    # ULICA
    # ==========================================

    prostokat(ax, 0, 0.2, 20, 0.55, "gray")

    for x in range(1, 20, 3):
        prostokat(ax, x, 0.43, 1.2, 0.08, "white")

    # Latarnie
    for x in [4.5, 8.5, 16]:

        ax.plot(
            [x, x],
            [0.75, 3.2],
            color="black",
            linewidth=5
        )

        prostokat(ax, x - 0.3, 3.1, 0.6, 0.5, "gold")
        kolo(ax, x, 3.35, 0.18, "yellow")
        gwiazdka(ax, x, 3.9, 180, "gold")

    # Krzewy
    for x in [0.2, 4, 16, 19.5]:
        kolo(ax, x, 1.0, 0.35, "forestgreen")
        kolo(ax, x + 0.3, 1.0, 0.35, "forestgreen")

    ax.text(
        10, 0.85,
        "MAGICZNA SWIATECZNA ULICA",
        color="white",
        fontsize=11,
        weight="bold",
        ha="center"
    )

    # ==========================================
    # SANIE
    # ==========================================

    ax.plot([9, 15], [1.2, 1.2], color="gold", linewidth=8)

    ax.plot(
        [9, 10, 14.5, 15.5],
        [0.9, 0.65, 0.65, 1.0],
        color="gold",
        linewidth=5
    )

    ax.plot([9, 9.5], [1.2, 2.0], color="gold", linewidth=5)
    ax.plot([10, 10], [1.2, 3.0], color="gold", linewidth=5)

    prostokat(ax, 10, 1.2, 3.8, 0.35, "darkred")

    # ==========================================
    # RENIFERY
    # ==========================================

    for i in range(3):
        renifer(ax, 5.5 + i * 1.5, 1.8, 0.9)

    ax.plot([6, 10], [1.8, 1.8], color="gold", linewidth=2)

    # ==========================================
    # WOREK Z PREZENTAMI
    # ==========================================

    elipsa(ax, 14, 3.1, 2.2, 2.5, "saddlebrown")
    elipsa(ax, 14, 4.35, 1.1, 0.35, "gold")

    prostokat(ax, 13.2, 4.2, 0.7, 0.8, "red")
    prostokat(ax, 14.1, 4.2, 0.7, 0.8, "green")

    prostokat(ax, 13.48, 4.2, 0.12, 0.8, "gold")
    prostokat(ax, 14.38, 4.2, 0.12, 0.8, "gold")

    kolo(ax, 13.54, 5.05, 0.12, "gold")
    kolo(ax, 14.44, 5.05, 0.12, "gold")

    # ==========================================
    # MIKOŁAJ
    # ==========================================

    elipsa(ax, 10.9, 2.3, 0.9, 1.4, "black")
    elipsa(ax, 12.5, 2.3, 0.9, 1.4, "black")

    elipsa(ax, 10.8, 1.65, 1.1, 0.45, "black")
    elipsa(ax, 12.6, 1.65, 1.1, 0.45, "black")

    elipsa(ax, 11.7, 4.1, 3.2, 4.0, "red")
    elipsa(ax, 11.7, 3.9, 3.0, 2.6, "firebrick")

    prostokat(ax, 10.3, 4.0, 2.8, 0.35, "white")
    prostokat(ax, 11.45, 3.95, 0.5, 0.45, "gold")

    elipsa(ax, 9.9, 4.3, 0.75, 2.1, "red")
    elipsa(ax, 13.5, 4.3, 0.75, 2.1, "red")

    elipsa(ax, 9.9, 3.25, 0.8, 0.35, "white")
    elipsa(ax, 13.5, 3.25, 0.8, 0.35, "white")

    kolo(ax, 9.9, 2.9, 0.3, "peachpuff")
    kolo(ax, 13.5, 2.9, 0.3, "peachpuff")

    # ==========================================
    # GŁOWA
    # ==========================================

    kolo(ax, 11.7, 7.2, 1.15, "peachpuff")

    kolo(ax, 10.65, 7.2, 0.25, "peachpuff")
    kolo(ax, 12.75, 7.2, 0.25, "peachpuff")

    kolo(ax, 11.3, 7.4, 0.08, "black")
    kolo(ax, 12.1, 7.4, 0.08, "black")

    kolo(ax, 11.7, 7.05, 0.2, "red")

    ax.plot(
        [11.35, 11.7, 12.05],
        [6.75, 6.6, 6.75],
        color="black",
        linewidth=2
    )

    # ==========================================
    # BRODA
    # ==========================================

    elipsa(ax, 11.7, 6.0, 2.0, 1.7, "white")

    elementy_brody = [
        (10.9, 6.2, 0.35),
        (11.3, 5.75, 0.4),
        (11.7, 5.55, 0.4),
        (12.1, 5.75, 0.4),
        (12.5, 6.2, 0.35)
    ]

    for x, y, r in elementy_brody:
        kolo(ax, x, y, r, "white")

    # ==========================================
    # CZAPKA
    # ==========================================

    czapka = patches.Polygon(
        [
            (10.65, 7.8),
            (12.75, 7.8),
            (12.2, 9.3),
            (11.5, 9.6)
        ],
        facecolor="red",
        edgecolor="black",
        linewidth=2
    )

    ax.add_patch(czapka)

    elipsa(ax, 11.7, 7.85, 2.3, 0.4, "white")
    kolo(ax, 11.5, 9.6, 0.3, "white")

    # ==========================================
    # OZDOBY
    # ==========================================

    gwiazdka(ax, 5, 10, 300, "gold")
    gwiazdka(ax, 16, 10, 300, "gold")

    ax.text(
        10, 11.3,
        "WESOLYCH SWIAT!",
        fontsize=25,
        color="gold",
        weight="bold",
        ha="center"
    )

    # ==========================================
    # INSTRUKCJA WARUNKOWA IF
    # ==========================================

    noc = True

    if noc:
        gwiazdka(ax, 7, 11, 250, "yellow")
        gwiazdka(ax, 14, 11, 250, "yellow")

    # ==========================================
    # USTAWIENIA KOŃCOWE
    # ==========================================

    ax.set_xlim(0, 20)
    ax.set_ylim(0, 12)

    ax.set_aspect("equal")
    ax.axis("off")

    plt.title(
        "SWIETY MIKOLAJ - MAGICZNE SWIETA",
        color="white",
        fontsize=20,
        pad=15
    )

    return fig


# ==========================================
# 6. WYŚWIETLANIE W STREAMLIT
# ==========================================

if st.button("🎄 Wygeneruj świąteczny obrazek"):

    fig = rysuj_swieta()

    st.pyplot(fig, use_container_width=True)

    plt.close(fig)

    st.success("Wesołych Świąt! 🎅🎁")

else:
    st.info("Kliknij przycisk, aby wygenerować świąteczny obrazek! 🎄")
