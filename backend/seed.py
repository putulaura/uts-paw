import json
from pathlib import Path
from app.database import SessionLocal
from app.models import Kategori, Item

# Membaca data resep dari file JSON
file_json = Path(__file__).parent.parent / "app" / "public" / "data" / "koleksi.json"

with open(file_json, "r", encoding="utf-8") as file:
    data_resep = json.load(file)

db = SessionLocal()

try:
    for resep in data_resep:
        nama_kategori = resep["kategori"]

        kategori = db.query(Kategori).filter(
            Kategori.nama == nama_kategori
        ).first()

        if kategori is None:
            kategori = Kategori(nama=nama_kategori)
            db.add(kategori)
            db.flush()

        item = Item(
            judul=resep["judul"],
            daerah_asal=resep["daerahAsal"],
            waktu_masak=resep["waktuMasak"],
            tingkat_kesulitan=resep["tingkatKesulitan"],
            kategori_id=kategori.id
        )

        db.add(item)

    db.commit()
    print("Berhasil memasukkan", len(data_resep), "resep ke database.")

except Exception as e:
    db.rollback()
    print("Terjadi kesalahan:", e)

finally:
    db.close()