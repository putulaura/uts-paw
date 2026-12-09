from pydantic import BaseModel, Field, ConfigDict


class ItemBase(BaseModel):
    judul: str = Field(min_length=3, max_length=150)
    daerahAsal: str = Field(min_length=2, max_length=100)
    waktuMasak: int = Field(gt=0)
    tingkatKesulitan: str
    kategori: str


class ItemCreate(ItemBase):
    pass


class ItemUpdate(ItemBase):
    pass


class ItemResponse(ItemBase):
    id: int

    model_config = ConfigDict(from_attributes=True)