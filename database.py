from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


URL_DATABASE = "mysql+pymysql://root:root@localhost:3306/fastapi_incidentes"

engine = create_engine(URL_DATABASE)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Incidencia(Base):
    __tablename__ = "incidencias"
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(150))
    descripcion = Column(Text)
    prioridad = Column(String(20))
    estado = Column(String(20))

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()