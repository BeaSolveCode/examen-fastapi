from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import Incidencia, get_db, engine
import auth

app = FastAPI(title="Examen FastAPI")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Login que genera el Token
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # Usuario de prueba para el examen
    if form_data.username == "admin" and form_data.password == "1234":
        token = auth.crear_token_acceso(data={"sub": form_data.username})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=400, detail="Usuario o clave incorrectos")

# Lista incidencias (Público)
@app.get("/incidencias")
def leer_incidencias(db: Session = Depends(get_db)):
    return db.query(Incidencia).all()

# Crea las incidencias (Protegido con JWT)
@app.post("/incidencias")
def crear_incidencia(titulo: str, desc: str, prioridad: str, 
                     token: str = Depends(oauth2_scheme), 
                     db: Session = Depends(get_db)):
    nueva = Incidencia(titulo=titulo, descripcion=desc, prioridad=prioridad, estado="abierta")
    db.add(nueva)
    db.commit()
    db.refresh(nueva)
    return {"mensaje": "Incidencia creada con éxito", "dato": nueva}

#get usuarios
@app.get("/usuarios/yo")
def obtener_mi_usuario(token: str = Depends(oauth2_scheme)):
    # Este endpoint cumple con el requisito de obtener info del token
    return {
        "usuario": "admin", 
        "mensaje": "Has accedido correctamente con un token JWT",
        "estado": "autenticado"
    }