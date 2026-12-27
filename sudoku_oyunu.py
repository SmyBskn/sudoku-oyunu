"""
Nasıl oynanır

- Zorluk seç: 1 kolay, 2 orta, 3 zor
- Hamle: satır sütun sayı. Örnek: 1 3 5, 1. satır 3. sütuna 5 yazar
- Silmek için sayıya 0 yaz: 1 3 0
- Komutlar: ipucu, çöz, çık
"""

import random

RAKAMLAR = {1, 2, 3, 4, 5, 6, 7, 8, 9}


def adaylar(tablo, r, c):
    """Bu hücreye yazılabilecek rakamları küme olarak verir."""
    satir = set(tablo[r])
    sutun = {tablo[i][c] for i in range(9)}
    kr, kc = r // 3 * 3, c // 3 * 3  # kutunun sol üst köşesi
    kutu = {tablo[i][j] for i in range(kr, kr + 3) for j in range(kc, kc + 3)}
    return RAKAMLAR - satir - sutun - kutu


def coz(tablo):
    """Tabloyu yerinde çözer. Çözüm yoksa False döner."""
    boslar = [(r, c) for r in range(9) for c in range(9) if tablo[r][c] == 0]
    if not boslar:
        return True
    # En az adayı olan hücreden başlamak işi hızlandırır
    r, c = min(boslar, key=lambda h: len(adaylar(tablo, *h)))
    secenekler = list(adaylar(tablo, r, c))
    random.shuffle(secenekler)
    for sayi in secenekler:
        tablo[r][c] = sayi
        if coz(tablo):
            return True
        tablo[r][c] = 0  # olmadı, geri al
    return False


def yeni_oyun(bos_sayisi):
    tablo = [[0] * 9 for _ in range(9)]
    coz(tablo)  # boş tabloyu rastgele doldurur
    hucreler = [(r, c) for r in range(9) for c in range(9)]
    for r, c in random.sample(hucreler, bos_sayisi):
        tablo[r][c] = 0
    return tablo


def yazdir(tablo):
    print("\n    1 2 3   4 5 6   7 8 9")
    for r in range(9):
        if r % 3 == 0:
            print("  +-------+-------+-------+")
        yazi = f"{r + 1} "
        for c in range(9):
            if c % 3 == 0:
                yazi += "| "
            yazi += (str(tablo[r][c]) if tablo[r][c] else ".") + " "
        print(yazi + "|")
    print("  +-------+-------+-------+")


def ipucu_ver(tablo):
    cozum = [satir[:] for satir in tablo]
    if not coz(cozum):
        print("Bu haliyle çözülemiyor, bir yerde yanlış sayı var.")
        return
    boslar = [(r, c) for r in range(9) for c in range(9) if tablo[r][c] == 0]
    r, c = random.choice(boslar)
    tablo[r][c] = cozum[r][c]
    print(f"İpucu: satır {r + 1}, sütun {c + 1} -> {cozum[r][c]}")


def main():
    print("=== SUDOKU ===")
    print(__doc__)  # en üstteki açıklamayı ekrana basar
    seviye = input("Zorluk (1 kolay, 2 orta, 3 zor): ").strip()
    tablo = yeni_oyun({"1": 30, "3": 50}.get(seviye, 40))
    ilk_hali = [satir[:] for satir in tablo]

    while True:
        yazdir(tablo)
        if all(0 not in satir for satir in tablo):
            print("Tebrikler, bitirdin!")
            break

        giris = input("Hamlen: ").strip().lower()
        if giris in ("çık", "cik"):
            break
        if giris == "ipucu":
            ipucu_ver(tablo)
            continue
        if giris in ("çöz", "coz"):
            cozum = [satir[:] for satir in ilk_hali]
            coz(cozum)
            yazdir(cozum)
            break

        try:
            r, c, sayi = [int(x) for x in giris.split()]
        except ValueError:
            print("Şöyle yaz: 1 3 5")
            continue
        if not (1 <= r <= 9 and 1 <= c <= 9 and 0 <= sayi <= 9):
            print("Satır ve sütun 1-9, sayı 0-9 arası olmalı.")
            continue
        r, c = r - 1, c - 1
        if ilk_hali[r][c] != 0:
            print("Bu hücre baştan dolu, değiştiremezsin.")
            continue

        eski = tablo[r][c]
        tablo[r][c] = 0
        if sayi != 0 and sayi not in adaylar(tablo, r, c):
            tablo[r][c] = eski
            print(f"{sayi} buraya olmaz: satırda, sütunda ya da kutuda var.")
            continue
        tablo[r][c] = sayi


if __name__ == "__main__":
    main()
