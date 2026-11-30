# Signal va Tasvirlarga Raqamli Ishlov Berish (Rang Modellari)

Ushbu loyiha tasvirlarning rang modellarini tahlil qilish, ularni alohida komponentlarga ajratish (RGB, HSV, YCbCr) hamda qayta tiklash jarayonlarini vizualizatsiya qilishga bag'ishlangan interaktiv laboratoriya dasturidir.

**Jonli sayt:** [https://abbos55.github.io/tasvirlar/](https://abbos55.github.io/tasvirlar/)

## Muallif
- **Talaba:** Abbosbek Odiljonov
- **Guruh:** 612-24
- **Yo'nalish:** Signal va tasvirlarga raqamli ishlov berish (17-Amaliy mashg'ulot)
- **GitHub:** [@Abbos55](https://github.com/Abbos55)

---

## Asosiy Imkoniyatlar

1. **9 ta Rang Komponentini Vizualizatsiya Qilish:**
   - **RGB:** $R$ (Qizil), $G$ (Yashil), $B$ (Ko'k)
   - **HSV:** $H$ (Rang tusi), $S$ (To'yinganlik), $V$ (Yorqinlik)
   - **YCbCr:** $Y$ (Luma/Ravshanlik), $Cb$ (Ko'k farqi), $Cr$ (Qizil farqi)
   - Har bir kanalni monoxrom (kulrang) yoki rangli tusda (tinted) ko'rish imkoniyati.

2. **Matematik Qayta Tiklash va Xatolikni Hisoblash:**
   - $RGB \to HSV \to RGB$ va maksimal absolyut xatolik ($E_{max}^{HSV}$).
   - $RGB \to YCbCr \to RGB$ va maksimal absolyut xatolik ($E_{max}^{YCbCr}$).

3. **Interaktiv Piksel Tahlili (Inspector):**
   - Kursor yordamida istalgan pikselni tanlash yoki markaziy pikselni ($qator = H/2, ustun = W/2$) avtomatik olish.
   - Tanlangan pikselning RGB $[0..1]$, HSV $[0..1]$, YCbCr $[0..1]$, RGB $[0..255]$ hamda HEX rang kodini ko'rish.

4. **HSV To'yinganligini (S) Boshqarish:**
   - $0.0\times$ dan $2.0\times$ gacha interaktiv slayder.
   - 17-amaliy sharti bo'yicha $0.4\times$ marta kamaytirish tezkor tugmasi.
   - Natijaviy tasvirni PNG formatida yuklab olish.

5. **Coded in Love (Zarrachalar Animatsiyasi):**
   - Tasvir qirralarini (edges) aniqlash va qirralardan chiroyli yulduzcha/uchqun zarrachalarini animatsiya qilib chizish.

6. **Nazariy Savol-Javoblar:**
   - 17-amaliy mashg'ulot bo'yicha nazariy tushuntirishlar va xulosalar.

---

## Foydalanish

Sayt to'g'ridan-to'g'ri brauzerda ishlaydi:
[https://abbos55.github.io/tasvirlar/](https://abbos55.github.io/tasvirlar/)
