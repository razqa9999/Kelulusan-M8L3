# Kelulusan-M8L3

# Bot Discord Shop

Bot Discord untuk melihat katalog item, meminta rekomendasi berdasarkan tema atau jumlah Orbs, dan menjawab pertanyaan umum tentang Discord Shop.

## Fitur dan perintah

| Perintah | Fungsi |
| --- | --- |
| `!shop` | Menampilkan katalog dan dropdown untuk memilih item. |
| `!rekomendasi <keinginan>` | Meminta 1–3 rekomendasi, misalnya `!rekomendasi tema galaksi budget 4000 orbs`. Tema lain yang bisa dicoba: `magic`, `badge`, `nitro`, `sakura`, `anime`, `fantasy`, `kucing`, dan `sihir`. Dropdown hasil rekomendasi hanya menampilkan item yang cocok. |
| `!bantuan` | Menampilkan ringkasan perintah. |
| `!pesanan` | Menampilkan lima tiket atau pilihan produk terbaru yang tersimpan. |

Pesan biasa juga dapat dijawab lewat FAQ, termasuk cara membeli item, mendapatkan Orbs, dan informasi durasi item. Saat bot menjawab pertanyaan tentang mendapatkan Orbs, dropdown produk tidak ditampilkan. Pertanyaan lain yang tidak cocok dengan FAQ akan diteruskan ke asisten Ollama.

Memilih produk atau menekan **Tanya Admin / Bantuan Lain** akan menyimpan tiket ke SQLite. Database `discord_shop.db` dan tabel `tiket_pesanan` dibuat otomatis saat bot mulai.

## Kebutuhan

- Python 3.10 atau lebih baru
- Bot Discord dengan **Message Content Intent** aktif di Discord Developer Portal
- Ollama terpasang dan berjalan
- Model Ollama `qwen2.5:3b`
- Paket Python `discord.py` dan `ollama`

SQLite (`sqlite3`) sudah termasuk dalam pustaka standar Python.

## Menjalankan bot

1. Pasang dependensi Python:

   ```powershell
   py -m pip install discord.py ollama
   ```

2. Tarik model Ollama yang digunakan bot:

   ```powershell
   ollama pull qwen2.5:3b
   ```

   Pastikan layanan Ollama tetap berjalan saat bot digunakan.

3. Buat bot di Discord Developer Portal, aktifkan **Message Content Intent**, lalu masukkan token bot ke variabel `TOKEN` di `main.py`. Jangan membagikan atau mengunggah token ke repositori publik.

4. Jalankan dari folder proyek:

   ```powershell
   py main.py
   ```

## Katalog

Daftar produk, kategori, harga, deskripsi, dan kata kunci rekomendasi berada di variabel `PRODUK_TOKO` dalam `main.py`. Perbarui data tersebut ketika menambah atau mengubah produk.
