import os
import sqlite3
from datetime import datetime

import discord
from discord.ext import commands
import ollama

# Ganti dengan token bot Discord baru dari Developer Portal
TOKEN = "YOUR_BOT_TOKEN"

PRODUK_TOKO = {
    
    "badge_apprentice": {
        "kategori": "Profile Badge",
        "nama": "Orbs Apprentice Badge",
        "harga": "120 Orbs",
        "deskripsi": "Lencana profil eksklusif Orbs Apprentice untuk kolektor awal.",
        "keywords": ["badge", "lencana", "apprentice", "murah"],
    },
    "nitro_3day": {
        "kategori": "Nitro Credit",
        "nama": "3-Day Nitro Credit",
        "harga": "1.400 Orbs",
        "deskripsi": "Akses fitur Discord Nitro selama 3 hari penuh.",
        "keywords": ["nitro", "3 day", "3 hari"],
    },
    "deco_magic_mists": {
        "kategori": "Avatar Decoration",
        "nama": "Magic Mists (Avatar Deco)",
        "harga": "3.500 Orbs",
        "deskripsi": "Bingkai kabut sihir bercahaya di sekeliling foto profil.",
        "keywords": ["magic", "mist", "kabut", "sihir", "avatar", "bingkai"],
    },
    "deco_infinite_swirl": {
        "kategori": "Avatar Decoration",
        "nama": "Infinite Swirl (Avatar Deco)",
        "harga": "3.500 Orbs",
        "deskripsi": "Bingkai pusaran energi kosmik animasi untuk avatar.",
        "keywords": ["galaksi", "kosmik", "swirl", "avatar", "bingkai"],
    },
    "deco_pondering_portal": {
        "kategori": "Avatar Decoration",
        "nama": "Pondering Portal (Avatar Deco)",
        "harga": "3.500 Orbs",
        "deskripsi": "Portal dimensi dengan percikan cahaya neon di sekitar avatar.",
        "keywords": ["portal", "dimensi", "neon", "avatar", "bingkai"],
    },
    "effect_magic_mists": {
        "kategori": "Profile Effect",
        "nama": "Magic Mists (Profile Effect)",
        "harga": "3.500 Orbs",
        "deskripsi": "Efek animasi kabut mistis saat profilmu dibuka orang lain.",
        "keywords": ["magic", "mist", "kabut", "mistis", "profile effect", "efek"],
    },
    "effect_infinite_swirl": {
        "kategori": "Profile Effect",
        "nama": "Infinite Swirl (Profile Effect)",
        "harga": "3.500 Orbs",
        "deskripsi": "Efek pusaran galaksi layar penuh pada kartu profilmu.",
        "keywords": ["galaksi", "kosmik", "swirl", "profile effect", "efek"],
    },
    "nameplate_cosmic": {
        "kategori": "Nameplate",
        "nama": "Cosmic Orbit Nameplate",
        "harga": "2.200 Orbs",
        "deskripsi": "Hiasan latar belakang animasi pada nama pengguna di daftar member.",
        "keywords": ["galaksi", "cosmic", "orbit", "kosmik", "nameplate"],
    },
    "bundle_infinite_swirl": {
        "kategori": "Shop Bundle",
        "nama": "3pc Infinite Swirl Bundle",
        "harga": "8.900 Orbs",
        "deskripsi": "Paket bundel lengkap berisi Avatar Decoration dan Profile Effect tema Infinite Swirl.",
        "keywords": ["bundle", "paket", "galaksi", "kosmik", "swirl"],
    },

    "deco_sakura": {
        "kategori": "Avatar Decoration",
        "nama": "Sakura (Avatar Deco)",
        "harga": "4.100 Orbs",
        "deskripsi": "Bingkai kelopak bunga sakura dari koleksi Anime.",
        "keywords": ["sakura", "bunga", "anime", "pink", "avatar", "bingkai"],
    },
    "deco_cat_ears": {
        "kategori": "Avatar Decoration",
        "nama": "Cat Ears (Avatar Deco)",
        "harga": "4.100 Orbs",
        "deskripsi": "Aksesori telinga kucing animasi untuk bingkai foto profil.",
        "keywords": ["kucing", "cat", "ears", "anime", "lucu", "avatar"],
    },
    "deco_wizard_hat": {
        "kategori": "Avatar Decoration",
        "nama": "Wizard Hat (Avatar Deco)",
        "harga": "4.100 Orbs",
        "deskripsi": "Topi penyihir klasik dari koleksi Fantasy di sekitar avatar.",
        "keywords": ["penyihir", "wizard", "fantasy", "topi", "avatar"],
    },
    "deco_dragon_balls": {
        "kategori": "Avatar Decoration",
        "nama": "Flaming Sword (Avatar Deco)",
        "harga": "4.100 Orbs",
        "deskripsi": "Efek pedang api menyala dari koleksi Fantasy untuk profilmu.",
        "keywords": ["api", "pedang", "sword", "fantasy", "avatar"],
    },
    "deco_mallow_jump": {
        "kategori": "Avatar Decoration",
        "nama": "Mallow Jump (Avatar Deco)",
        "harga": "4.100 Orbs",
        "deskripsi": "Karakter marshmallow memantul ceria di sekitar foto profil.",
        "keywords": ["mallow", "marshmallow", "lucu", "putih", "avatar"],
    },
    "effect_hydro_blast": {
        "kategori": "Profile Effect",
        "nama": "Hydro Blast (Profile Effect)",
        "harga": "4.100 Orbs",
        "deskripsi": "Ledakan gelombang air animasi saat kartu profil dibuka.",
        "keywords": ["air", "hydro", "biru", "anime", "profile effect", "efek"],
    },
    "effect_sakura_dreams": {
        "kategori": "Profile Effect",
        "nama": "Sakura Dreams (Profile Effect)",
        "harga": "4.100 Orbs",
        "deskripsi": "Hujan kelopak bunga sakura memenuhi tampilan kartu profil.",
        "keywords": ["sakura", "bunga", "pink", "anime", "profile effect", "efek"],
    },
    "effect_mystic_vortex": {
        "kategori": "Profile Effect",
        "nama": "Mystic Vortex (Profile Effect)",
        "harga": "4.100 Orbs",
        "deskripsi": "Pusaran sihir bercahaya dari koleksi Fantasy pada profil.",
        "keywords": ["sihir", "vortex", "fantasy", "ungu", "profile effect", "efek"],
    },
}


FAQ_DATA = {
    "cara_beli": {
        "pertanyaan": "Bagaimana cara beli item pakai Orbs di Discord?",
        "jawaban": (
            "1. Buka aplikasi Discord.\n"
            "2. Buka tab **Shop**.\n"
            "3. Pilih **Orbs Exclusives** atau gunakan pencarian.\n"
            "4. Klik item, lalu tekan **Claim / Buy with Orbs**."
        ),
        "keywords": [
            "beli",
            "membeli",
            "bayar",
            "pembayaran",
            "pembelian",
            "tukar",
            "klaim",
            "claim",
        ],
    },
    "cari_orbs": {
        "pertanyaan": "Bagaimana cara mendapatkan Orbs di Discord?",
        "jawaban": (
            "Buka **Discover → Quests**, lalu kerjakan quest game atau video "
            "yang menawarkan Orbs sebagai hadiah."
        ),
        "keywords": [
            "dapat",
            "dapet",
            "mendapat",
            "mendapatkan",
            "dapatkan",
            "cari",
            "kumpul",
            "quest",
            "quests",
            "gratis",
            "orbs gratis",
        ],
    },
    "permanen": {
        "pertanyaan": "Apakah item dari Discord Shop bersifat permanen?",
        "jawaban": (
            "Avatar Decoration, Profile Effect, dan Nameplate yang sudah diklaim "
            "dengan Orbs umumnya bersifat permanen di akun."
        ),
        "keywords": [
            "permanen",
            "hilang",
            "selamanya",
            "durasi",
            "asli",
        ],
    },
}

DAFTAR_PRODUK_TEKS = "\n".join(
    [
        f"- [{produk['kategori']}] {produk['nama']} "
        f"| Harga: {produk['harga']} "
        f"| Info: {produk['deskripsi']}"
        for produk in PRODUK_TOKO.values()
    ]
)

DAFTAR_FAQ_TEKS = "\n".join(
    [
        f"- {data['pertanyaan']}: {data['jawaban']}"
        for data in FAQ_DATA.values()
    ]
)


def ambil_rekomendasi_produk(
    keinginan: str,
    teks_ai: str = "",
    maks: int = 3,
) -> list[str]:
    nilai_produk: list[tuple[int, int, str]] = []

    def hitung_skor(teks: str, produk: dict, kata_kunci: list[str]) -> int:
        teks = teks.lower()
        nama = produk["nama"].lower()
        skor = 100 if nama in teks else 0

        for kata in nama.replace("(", " ").replace(")", "").split():
            kata = kata.strip("- ")
            if len(kata) >= 3 and kata in teks:
                skor += 10

        for kata in [*kata_kunci, produk["kategori"].lower()]:
            if kata and kata in teks:
                skor += 15

        for kata in produk["deskripsi"].lower().split():
            kata = kata.strip(".,()")
            if len(kata) >= 5 and kata in teks:
                skor += 2

        return skor

    for key, produk in PRODUK_TOKO.items():
        kata_kunci = [keyword.lower() for keyword in produk.get("keywords", [])]
        skor_keinginan = hitung_skor(keinginan, produk, kata_kunci)
        skor_ai = hitung_skor(teks_ai, produk, kata_kunci)
        if skor_keinginan or skor_ai:
            nilai_produk.append((skor_keinginan, skor_ai, key))

    nilai_produk.sort(key=lambda item: (-item[0], -item[1]))
    hasil = [key for _, _, key in nilai_produk[:maks]]

    if not hasil:
        hasil = list(PRODUK_TOKO.keys())[:maks]

    return hasil

KONTEKS_AI = f"""
KATALOG DISCORD SHOP:
{DAFTAR_PRODUK_TEKS}

FAQ DISCORD SHOP:
{DAFTAR_FAQ_TEKS}
"""

DB_NAME = "discord_shop.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tiket_pesanan (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            username TEXT NOT NULL,
            kategori TEXT NOT NULL,
            detail TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()


def simpan_tiket(user_id: str, username: str, kategori: str, detail: str) -> int:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tiket_pesanan
        (user_id, username, kategori, detail, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            user_id,
            username,
            kategori,
            detail,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ),
    )

    ticket_id = cursor.lastrowid
    conn.commit()
    conn.close()

    return ticket_id


class ShopSelect(discord.ui.Select):
    def __init__(self, author_id: int, product_keys: list[str] | None = None):
        self.author_id = author_id
        daftar_kunci = product_keys if product_keys is not None else list(PRODUK_TOKO)

        options = [
            discord.SelectOption(
                label=f"{produk['nama']} ({produk['harga']})",
                value=key,
                description=produk["kategori"],
            )
            for key, produk in (
                (key, PRODUK_TOKO[key])
                for key in daftar_kunci
                if key in PRODUK_TOKO
            )
        ]

        super().__init__(
            placeholder="Pilih item untuk melihat cara klaim...",
            min_values=1,
            max_values=1,
            options=options,
        )

    async def callback(self, interaction: discord.Interaction):
        if interaction.user.id != self.author_id:
            await interaction.response.send_message(
                "Menu ini hanya bisa digunakan pengguna yang membuka katalog.",
                ephemeral=True,
            )
            return

        produk = PRODUK_TOKO[self.values[0]]

        ticket_id = simpan_tiket(
            user_id=str(interaction.user.id),
            username=str(interaction.user),
            kategori=produk["kategori"],
            detail=f"{produk['nama']} ({produk['harga']})",
        )

        embed = discord.Embed(
            title="Panduan Klaim Discord Shop",
            description=(
                f"Halo **{interaction.user.display_name}**.\n"
                f"Pilihanmu sudah dicatat sebagai tiket **#{ticket_id}**.\n\n"
                f"**Item:** {produk['nama']}\n"
                f"**Harga:** {produk['harga']}\n\n"
                "**Cara klaim:**\n"
                "1. Buka Discord dan masuk ke tab **Shop**.\n"
                f"2. Cari `{produk['nama']}`.\n"
                "3. Klik **Buy / Claim with Orbs**."
            ),
            color=discord.Color.fuchsia(),
        )

        await interaction.response.send_message(embed=embed)


class ShopView(discord.ui.View):
    def __init__(
        self,
        user_question: str,
        author_id: int,
        product_keys: list[str] | None = None,
        include_product_select: bool = True,
    ):
        super().__init__(timeout=180)
        self.user_question = user_question
        self.author_id = author_id
        if include_product_select:
            self.add_item(ShopSelect(author_id, product_keys))

    @discord.ui.button(
        label="Tanya Admin / Bantuan Lain",
        style=discord.ButtonStyle.secondary,
        emoji="💬",
    )
    async def btn_request(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ):
        if interaction.user.id != self.author_id:
            await interaction.response.send_message(
                "Tombol ini hanya bisa digunakan pengguna yang mengirim pesan.",
                ephemeral=True,
            )
            return

        ticket_id = simpan_tiket(
            user_id=str(interaction.user.id),
            username=str(interaction.user),
            kategori="BANTUAN ADMIN",
            detail=self.user_question,
        )

        embed = discord.Embed(
            title="Diteruskan ke Admin",
            description=(
                f"Pertanyaanmu dicatat sebagai tiket **#{ticket_id}**.\n"
                f"Detail: *{self.user_question}*"
            ),
            color=discord.Color.blue(),
        )

        for child in self.children:
            child.disabled = True

        await interaction.response.edit_message(embed=embed, view=self)


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    init_db()
    print(f"Bot Discord Shop ({bot.user}) siap!")


@bot.command(name="shop")
async def shop(ctx):
    embed = discord.Embed(
        title="Katalog Discord Shop",
        description="Pilih item dari menu dropdown untuk melihat cara klaim.",
        color=discord.Color.fuchsia(),
    )

    for produk in PRODUK_TOKO.values():
        embed.add_field(
            name=f"[{produk['kategori']}] {produk['nama']} — {produk['harga']}",
            value=produk["deskripsi"],
            inline=False,
        )

    view = ShopView(
        user_question="Membuka !shop",
        author_id=ctx.author.id,
    )

    await ctx.send(embed=embed, view=view)


@bot.command(name="rekomendasi")
async def rekomendasi(ctx, *, keinginan: str = None):
    if not keinginan:
        await ctx.reply(
            "Tulis keinginan atau jumlah Orbs setelah perintah.\n"
            "Contoh: `!rekomendasi tema galaksi budget 4000 orbs`\n"
            "Tema/produk lain: `magic`, `badge`, `nitro`, `sakura`, "
            "`anime`, `fantasy`, `kucing`, atau `sihir`."
        )
        return

    async with ctx.typing():
        try:
            client = ollama.AsyncClient()

            response = await client.chat(
                model="qwen2.5:3b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Kamu adalah asisten ramah Discord Shop. "
                            "Berikan 1 sampai 3 rekomendasi yang paling cocok "
                            "hanya dari katalog berikut:\n"
                            f"{DAFTAR_PRODUK_TEKS}\n\n"
                            "Sebutkan nama persis setiap produk, harga Orbs, dan "
                            "alasan singkat. "
                            "Cara membeli: buka Shop, cari nama item, lalu klik "
                            "Claim atau Buy with Orbs. "
                            "Jawab singkat dalam Bahasa Indonesia."
                        ),
                    },
                    {
                        "role": "user",
                        "content": f"Keinginan pembeli: {keinginan}",
                    },
                ],
            )

            embed = discord.Embed(
                title="Rekomendasi Item Untukmu",
                description=response["message"]["content"],
                color=discord.Color.gold(),
            )

            embed.set_footer(
                text="Pilih item dari menu untuk melihat langkah klaim."
            )

            produk_rekomendasi = ambil_rekomendasi_produk(
                keinginan,
                response["message"]["content"],
            )
            view = ShopView(
                user_question=f"!rekomendasi {keinginan}",
                author_id=ctx.author.id,
                product_keys=produk_rekomendasi,
            )

            await ctx.reply(embed=embed, view=view)

        except Exception as error:
            print(f"Error Ollama Rekomendasi: {error}")
            await ctx.reply(
                "⚠️ Fitur rekomendasi sedang tidak tersedia. "
                "Gunakan `!shop` untuk melihat katalog."
            )


@bot.command(name="bantuan")
async def bantuan(ctx):
    embed = discord.Embed(
        title="Asisten Discord Shop",
        description=(
            "• `!shop` — melihat katalog\n"
            "• `!rekomendasi <keinginan>` — meminta rekomendasi\n"
            "• Ketik pertanyaan bebas tentang Shop atau Orbs"
        ),
        color=discord.Color.teal(),
    )

    await ctx.send(embed=embed)


@bot.command(name="pesanan")
async def lihat_pesanan(ctx):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, username, kategori, detail, created_at
        FROM tiket_pesanan
        ORDER BY id DESC
        LIMIT 5
        """
    )

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        await ctx.send("Belum ada riwayat pilihan atau tiket.")
        return

    embed = discord.Embed(
        title="5 Riwayat Terbaru",
        color=discord.Color.purple(),
    )

    for row in rows:
        embed.add_field(
            name=f"#{row[0]} • {row[2]} • {row[4]}",
            value=f"Pengguna: {row[1]}\nDetail: {row[3]}",
            inline=False,
        )

    await ctx.send(embed=embed)


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    if message.content.startswith("!"):
        await bot.process_commands(message)
        return

    pesan = message.content.strip()

    if not pesan:
        return

    for faq_key, data in FAQ_DATA.items():
        if any(keyword in pesan.lower() for keyword in data["keywords"]):
            embed = discord.Embed(
                title=data["pertanyaan"],
                description=data["jawaban"],
                color=discord.Color.green(),
            )

            view = ShopView(
                user_question=pesan,
                author_id=message.author.id,
                include_product_select=faq_key != "cari_orbs",
            )

            await message.reply(embed=embed, view=view)
            return

    async with message.channel.typing():
        try:
            client = ollama.AsyncClient()

            response = await client.chat(
                model="qwen2.5:3b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "Kamu adalah asisten Discord Shop. "
                            "Jawab singkat dalam Bahasa Indonesia hanya "
                            f"berdasarkan data berikut:\n{KONTEKS_AI}\n"
                            "Jangan menyebut QRIS, transfer bank, atau uang asli."
                        ),
                    },
                    {
                        "role": "user",
                        "content": pesan,
                    },
                ],
            )

            embed = discord.Embed(
                title="Asisten Discord Shop",
                description=response["message"]["content"],
                color=discord.Color.fuchsia(),
            )

            view = ShopView(
                user_question=pesan,
                author_id=message.author.id,
            )

            await message.reply(embed=embed, view=view)

        except Exception as error:
            print(f"Error Ollama: {error}")
            await message.reply(
                "AI sedang tidak tersedia. "
                "Silakan ketik `!shop` untuk melihat katalog."
            )


if not TOKEN or TOKEN == "ISI_TOKEN_BOT_BARU_DI_SINI":
    raise RuntimeError(
        "Isi token bot Discord pada variabel TOKEN di bagian atas file."
    )

bot.run(TOKEN.strip())
