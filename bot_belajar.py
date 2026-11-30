import json
import os
import re
from difflib import SequenceMatcher

FILE_MEMORI = "memori_bot.json"

MEMORI_AWAL = {
    "halo": "Halo! Ada yang bisa kubantu?",
    "apa kabar": "Kabarku baik. Bagaimana kabarmu?",
    "siapa kamu": "Aku bot sederhana yang bisa menyimpan jawaban baru darimu.",
    "bantuan": "Ketik pesan apa saja. Jika aku belum tahu jawabannya, kamu bisa mengajarkannya.",
    "siapa burhan": "seseorang yang mungkin anda kenal✊🗿"
}


def bersihkan_teks(teks: str) -> str:
    teks = teks.lower().strip()
    teks = re.sub(r"[^\w\s]", "", teks)
    return re.sub(r"\s+", " ", teks)


def muat_memori() -> dict:
    if os.path.exists(FILE_MEMORI):
        with open(FILE_MEMORI, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict) and data:
                return data
    simpan_memori(MEMORI_AWAL)
    return MEMORI_AWAL.copy()


def simpan_memori(memori: dict) -> None:
    with open(FILE_MEMORI, "w", encoding="utf-8") as f:
        json.dump(memori, f, ensure_ascii=False, indent=2)


def cari_jawaban(pertanyaan: str, memori: dict, ambang_kemiripan: float = 0.65):
    kunci_bersih = bersihkan_teks(pertanyaan)
    if not kunci_bersih:
        return None, 0.0

    if kunci_bersih in memori:
        return memori[kunci_bersih], 1.0

    terbaik_kunci = None
    skor_terbaik = 0.0

    for kunci in memori:
        rasio = SequenceMatcher(None, kunci_bersih, kunci).ratio()
        if rasio > skor_terbaik:
            skor_terbaik = rasio
            terbaik_kunci = kunci

    if terbaik_kunci and skor_terbaik >= ambang_kemiripan:
        return memori[terbaik_kunci], skor_terbaik

    return None, skor_terbaik


def jalankan_bot() -> None:
    memori = muat_memori()
    print("=== Bot Belajar Mandiri Aktif ===")
    print("Ketik 'keluar' untuk berhenti, atau 'ajarkan' untuk menambah pengetahuan.\n")

    while True:
        try:
            pesan = input("Kamu: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Sampai jumpa!")
            break

        if not pesan:
            continue

        bersih = bersihkan_teks(pesan)
        if bersih in ("keluar", "exit", "quit"):
            print("Bot: Sampai jumpa! Memori sudah tersimpan.")
            break

        if bersih == "ajarkan":
            pertanyaan_baru = input("  Pemicu / pertanyaan: ").strip()
            jawaban_baru = input("  Jawaban bot: ").strip()
            kunci = bersihkan_teks(pertanyaan_baru)
            if kunci and jawaban_baru:
                memori[kunci] = jawaban_baru
                simpan_memori(memori)
                print("Bot: Sip, sudah kuingat!\n")
            else:
                print("Bot: Input kosong, tidak ada yang disimpan.\n")
            continue

        jawaban, skor = cari_jawaban(pesan, memori)
        if jawaban:
            print(f"Bot ({skor:.0%}): {jawaban}\n")
        else:
            print("Bot: Aku belum tahu jawabannya. Mau ajari aku? (ketik jawabannya, atau tekan Enter untuk melewati)")
            ajaran = input("  Jawaban baru: ").strip()
            if ajaran:
                memori[bersih] = ajaran
                simpan_memori(memori)
                print("Bot: Terima kasih! Sekarang aku sudah belajar sesuatu yang baru.\n")
            else:
                print("Bot: Baik, kita lanjut.\n")


if __name__ == "__main
__":
    jalankan_bot()
