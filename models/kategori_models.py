from sqlalchemy import Column, Integer, String, Text, ForeignKey
from config.database import Base

class Kategori(Base):
    __tablename__ = "kategori"

    id_kategori = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nama_kategori = Column(String(100), nullable=False)
   
