# Sudoku Oyunu

Terminalde oynanan basit bir 9x9 Sudoku. Sadece Python 3 yeterli, ek kütüphane gerekmez.

## Çalıştırma

```
python sudoku_oyunu.py
```

## Nasıl oynanır

- Zorluk seç: 1 kolay, 2 orta, 3 zor
- Hamle: `satır sütun sayı`. Örnek: `1 3 5`, 1. satır 3. sütuna 5 yazar
- Silmek için sayıya 0 yaz: `1 3 0`
- Komutlar: `ipucu`, `çöz`, `çık`

## Nasıl çalışır

Bir hücreye yazılabilecek rakamlar kümelerle bulunur:

```
{1..9} - satırdakiler - sütundakiler - kutudakiler
```

Çözücü, boş hücrelere bu adayları sırayla dener, tıkanınca geri döner (backtracking).

Bazı tabloların birden fazla çözümü olabilir. Kurallara uyan her çözüm kabul edilir.

## Lisans

MIT
