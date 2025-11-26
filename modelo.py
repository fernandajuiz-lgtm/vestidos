from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

# -------------------------
# TABELA CLIENTE
# -------------------------
class Cliente(Base):
    __tablename__ = "cliente"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    cpf = Column(String(14), nullable=False, unique=True)

    vestidos = relationship("Vestido", back_populates="cliente")

    def __repr__(self):
        return f"<Cliente id={self.id} nome='{self.nome}'>"


# -------------------------
# TABELA VESTIDOS
# -------------------------
class Vestido(Base):
    __tablename__ = "vestidos"

    id_vestido = Column(Integer, primary_key=True, autoincrement=True)
    status = Column(String(20), nullable=False, default="disponivel")
    id_cliente = Column(Integer, ForeignKey("cliente.id"))
    descricao_vestido = Column(String(255), nullable=False)
    imagem_url = Column(String(500))

    cliente = relationship("Cliente", back_populates="vestidos")

    def __repr__(self):
        return f"<Vestido id={self.id_vestido} status={self.status}>"
