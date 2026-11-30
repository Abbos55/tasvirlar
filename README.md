# Signal va Tasvirlarga Raqamli Ishlov Berish (Rang Modellari)

Ushbu loyiha tasvirlarning rang modellarini tahlil qilish, ularni alohida komponentlarga ajratish (RGB, HSV, YCbCr) hamda qayta tiklash jarayonlarini vizualizatsiya qilishga bag'ishlangan interaktiv laboratoriya dasturidir.

**Jonli sayt havolasi:** [https://abbos55.github.io/tasvirlar/](https://abbos55.github.io/tasvirlar/)

*(Shuningdek, Nutq signallari tahlili sahifasi: [https://abbos55.github.io/tasvirlar/nutq.html](https://abbos55.github.io/tasvirlar/nutq.html))*

---

## Muallif
- **Talaba:** Abbosbek Odiljonov
- **Guruh:** 612-24
- **Yo'nalish:** Signal va tasvirlarga raqamli ishlov berish (17-Amaliy mashg'ulot)
- **GitHub:** [@Abbos55](https://github.com/Abbos55)

---

## Asosiy Imkoniyatlar:
1. **9 ta Rang Komponentini Vizualizatsiya Qilish:**
   - **RGB:** $R$ (Qizil), $G$ (Yashil), $B$ (Ko'k)
   - **HSV:** $H$ (Rang tusi), $S$ (To'yinganlik), $V$ (Yorqinlik)
   - **YCbCr:** $Y$ (Luma/Ravshanlik), $Cb$ (Ko'k farqi), $Cr$ (Qizil farqi)
   - Har bir kanalni monoxrom (kulrang) yoki rangli tusda (tinted) ko'rish.
2. **Matematik Qayta Tiklash va Xatolikni Hisoblash:**
   - $RGB \to HSV \to RGB$ va maksimal absolyut xatolik ($E_{max}^{HSV}$).
   - $RGB \to YCbCr \to RGB$ va maksimal absolyut xatolik ($E_{max}^{YCbCr}$).
3. **Interaktiv Piksel Tahlili (Inspector):**
   - Kursor orqali istalgan pikselni tanlash yoki markaziy pikselni avtomatik olish.
   - Tanlangan pikselning RGB, HSV, YCbCr hamda HEX kodini ko'rish.
4. **HSV To'yinganligini (S) Boshqarish:**
   - $0.0\times$ dan $2.0\times$ gacha slayder va $0.4\times$ marta kamaytirish tezkor tugmasi.
   - Natijani yuklab olish.
5. **Coded in Love (Zarrachalar Animatsiyasi):**
   - Tasvir qirralaridan (edges) nurli uchqun/yulduzcha animatsiyasi.
6. **Nazariy Savol-Javoblar:**
   - 17-amaliy mashg'ulot nazariy qismi.
