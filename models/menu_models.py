from sqlalchemy import Column, Integer, String, Text, ForeignKey
from config.database import Base

class Menu(Base):
    __tablename__ = "menus"

    id_menu = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nama_menu = Column(String(100), nullable=False)
    price = Column(Integer, nullable=False)
    category = Column(String(100), nullable=False)
    image_url = Column(String(255), nullable=True)
    deskripsi = Column(Text, nullable=True)
   
