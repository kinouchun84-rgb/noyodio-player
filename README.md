# NOYODIO Player

O‘zbekcha vertikal video pleyer. Bir nechta mahalliy faylni ketma-ket tomosha qilish uchun yaratilgan. Server va akkaunt talab qilmaydi.

## Ishlatish

1. index.html faylini brauzerda oching.
2. “Video tanlash” orqali bir yoki bir nechta video tanlang. 2.mp4 fayli 10.mp4 dan avval ijro etiladi.
3. Keyingi qismga o‘tish uchun yuqoriga suring yoki “Keyingi”ni bosing. Tezlik tugmasi 0.75× dan 2× gacha ishlaydi.

Video yuborilmaydi. Fayl nomi, hajmi, o‘zgargan vaqti va ko‘rish pozitsiyasi brauzerning localStorage xotirasida saqlanadi. Ro‘yxatni tozalash tarixni saqlab qoladi. Tarixni o‘chirish uchun brauzer sayt ma’lumotlarini tozalang. Ayrim brauzerlar mahalliy fayllarda bu xotirani cheklaydi. Video formatlari va avtomatik ijro brauzerga bog‘liq.

## Tests

Run `node test.cjs` with Node.js 20+ for simulated player logic. For browser integration tests install Python 3, FFmpeg with libx264, then run:

    python -m pip install playwright
    python -m playwright install chromium
    python test.py

## Contributing

Please include reproduction steps, device, browser and the expected behavior in issues. Use synthetic test media. For pull requests, run both test suites and describe the user-visible change. Accessibility and translation improvements are welcome.
