from sqlalchemy import Column, Integer, String, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from .database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id = Column(Integer, primary_key=True, index=True)
    nama = Column(String(100), nullable=False, unique=True)

    items = relationship("Item", back_populates="kategori")


class Item(Base):
    __tablename__ = "item"

    __table_args__ = (
        CheckConstraint("waktu_masak > 0", name="cek_waktu_masak"),
        CheckConstraint(
            "tingkat_kesulitan IN ('Mudah', 'Sedang', 'Sulit')",
            name="cek_tingkat_kesulitan"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    judul = Column(String(150), nullable=False)
    daerah_asal = Column(String(100), nullable=False)
    waktu_masak = Column(Integer, nullable=False)
    tingkat_kesulitan = Column(String(20), nullable=False)
    kategori_id = Column(Integer, ForeignKey("kategori.id"), nullable=False)

    kategori = relationship("Kategori", back_populates="items")