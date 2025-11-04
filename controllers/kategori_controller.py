from flask import jsonify, request
from config.database import get_db
from models.kategori_models import Kategori
from sqlalchemy.orm import Session
from datetime import datetime

def get_all_kategori():
    db: Session = next(get_db())
    data = db.query(Kategori).all()
    return jsonify([{
        "id_kategori": k.id_kategori,
        "nama_kategori": k.nama_kategori,
    } for k in data])

def add_kategori():  
    db: Session = next(get_db())
    body = request.json

    new_data = Kategori(
        nama_kategori=body["nama_kategori"],
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return jsonify({
        "message": "Data berhasil ditambahkan",
        "data": {
            "id_kategori": new_data.id_kategori,
            "nama_kategori": new_data.nama_kategori,
        }
    }), 201

def update_kategori(id_kategori):
    db: Session = next(get_db())
    body = request.json

    kategori = db.query(Kategori).filter(Kategori.id_kategori == id_kategori).first()
    if not kategori:
        return jsonify({"message": "kategori tidak ditemukan"}), 404

    # Update field sesuai data yang dikirim
    kategori.nama_kategori = body.get("nama_kategori", kategori.nama_kategori)

    db.commit()
    db.refresh(kategori)

    return jsonify({
        "message": "Data berhasil diperbarui",
        "data": {
            "id_kategori": kategori.id_kategori,
            "nama_kategori": kategori.nama_kategori,
        }
    }), 200


# =========================
# DELETE DATA KATEGORI
# =========================
def delete_kategori(id_kategori):
    db: Session = next(get_db())
    kategori = db.query(Kategori).filter(Kategori.id_kategori == id_kategori).first()
    if not kategori:
        return jsonify({"message": "kategori tidak ditemukan"}), 404

    db.delete(kategori)
    db.commit()

    return jsonify({"message": f"Data kategori dengan id {id_kategori} berhasil dihapus"}), 200