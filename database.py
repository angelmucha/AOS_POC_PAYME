from sqlalchemy import create_engine, Column, Integer, String, Float, Date, Numeric
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship, sessionmaker
from dotenv import load_dotenv
import os
load_dotenv()

Base = declarative_base()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

class Deudores(Base):
    __tablename__ = "deudores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    dni = Column(String(20), unique=True, nullable=False)
    nombre = Column(String(100), nullable=False)
    deuda = Column(Numeric(12,2), nullable=False)
    fecha_vencimiento = Column(Date, nullable=False)
    estado = Column(String(50), default="pendiente")

def init_db():
    Base.metadata.create_all(engine)
