from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os
from modelo import Base, Cliente, Vestido

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

app = Flask(__name__)
CORS(app)  # habilita CORS

# Serve o HTML
@app.route("/")
def index():
    return send_from_directory(os.path.dirname(__file__), "index.html")

# API de vestidos
@app.route("/vestidos")
def get_vestidos():
    session = SessionLocal()
    vestidos = session.query(Vestido).all()
    session.close()
    return jsonify([
        {
            "id_vestido": v.id_vestido,
            "descricao_vestido": v.descricao_vestido,
            "status": v.status,
            "id_cliente": v.id_cliente,
            "imagem_url": v.imagem_url
        } for v in vestidos
    ])

if __name__ == "__main__":
    app.run(debug=True)