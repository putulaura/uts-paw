from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from .database import get_db
from .models import Kategori, Item
from .schemas import ItemCreate, ItemUpdate

app = FastAPI(title="API Resep Nusantara")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


def format_item(item):
    return {
        "id": item.id,
        "judul": item.judul,
        "kategori": item.kategori.nama,
        "daerahAsal": item.daerah_asal,
        "waktuMasak": item.waktu_masak,
        "tingkatKesulitan": item.tingkat_kesulitan
    }


@app.get("/")
def beranda():
    return {"pesan": "API Resep Nusantara aktif"}


@app.get("/item")
def get_items(db: Session = Depends(get_db)):
    items = db.query(Item).all()
    return [format_item(item) for item in items]


@app.get("/item/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()

    if item is None:
        raise HTTPException(status_code=404, detail="Resep tidak ditemukan")

    return format_item(item)


@app.post("/item")
def tambah_item(data: ItemCreate, db: Session = Depends(get_db)):
    kategori = db.query(Kategori).filter(
        Kategori.nama == data.kategori
    ).first()

    if kategori is None:
        kategori = Kategori(nama=data.kategori)
        db.add(kategori)
        db.flush()

    item = Item(
        judul=data.judul,
        daerah_asal=data.daerahAsal,
        waktu_masak=data.waktuMasak,
        tingkat_kesulitan=data.tingkatKesulitan,
        kategori_id=kategori.id
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return format_item(item)


@app.put("/item/{item_id}")
def ubah_item(
    item_id: int,
    data: ItemUpdate,
    db: Session = Depends(get_db)
):
    item = db.query(Item).filter(Item.id == item_id).first()

    if item is None:
        raise HTTPException(status_code=404, detail="Resep tidak ditemukan")

    kategori = db.query(Kategori).filter(
        Kategori.nama == data.kategori
    ).first()

    if kategori is None:
        kategori = Kategori(nama=data.kategori)
        db.add(kategori)
        db.flush()

    item.judul = data.judul
    item.daerah_asal = data.daerahAsal
    item.waktu_masak = data.waktuMasak
    item.tingkat_kesulitan = data.tingkatKesulitan
    item.kategori_id = kategori.id

    db.commit()
    db.refresh(item)

    return format_item(item)


@app.delete("/item/{item_id}")
def hapus_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == item_id).first()

    if item is None:
        raise HTTPException(status_code=404, detail="Resep tidak ditemukan")

    db.delete(item)
    db.commit()

    return {"pesan": "Resep berhasil dihapus"}