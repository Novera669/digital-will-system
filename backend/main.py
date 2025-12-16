# main.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

import models, schemas
from models import User, Asset
from database import Base, engine, get_db

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Frontend URL
origins = ["http://localhost:3000"]

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- Test DB ----------
@app.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    try:
        user = db.query(User).first()
        if user:
            return {"message": "DB connected!", "first_user": {"id": user.id, "name": user.name}}
        return {"message": "DB connected!", "first_user": None}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------- Root ----------
@app.get("/")
def read_root():
    return {"message": "Digital Will API is running!"}

# ---------- USERS ----------
@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return [{"id": u.id, "name": u.name, "email": u.email, "role": u.role} for u in users]

@app.post("/users")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        new_user = User(**user.dict())
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return {"id": new_user.id, "name": new_user.name, "email": new_user.email, "role": new_user.role}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.put("/users/{user_id}")
def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.name = user.name
    db_user.email = user.email
    db_user.role = user.role
    db.commit()
    db.refresh(db_user)
    return db_user

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(db_user)
    db.commit()
    return {"message": f"User {user_id} deleted successfully"}


# ---------- ASSETS ----------
@app.get("/assets")
def get_assets(db: Session = Depends(get_db)):
    try:
        assets = db.query(Asset).all()
        return [
            {
                "id": a.id,
                "title": a.title,
                "description": a.description,
                "owner_id": a.owner_id,
                "owner_name": a.owner.name if a.owner else None,
                "beneficiary_id": a.beneficiary_id,
                "beneficiary_name": a.beneficiary.name if a.beneficiary else None
            }
            for a in assets
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/assets")
def create_asset(asset: schemas.AssetCreate, db: Session = Depends(get_db)):
    # Validate owner
    owner = db.query(User).filter(User.id == asset.owner_id).first()
    if not owner:
        raise HTTPException(status_code=400, detail=f"Owner with id {asset.owner_id} does not exist")

    # Validate beneficiary only if provided and valid
    beneficiary = None
    if asset.beneficiary_id not in (None, 0):
        beneficiary = db.query(User).filter(User.id == asset.beneficiary_id).first()
        if not beneficiary:
            raise HTTPException(
                status_code=400,
                detail=f"Beneficiary with id {asset.beneficiary_id} does not exist"
            )

    # Create asset
    new_asset = Asset(**asset.dict())
    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)

    return {
        "id": new_asset.id,
        "title": new_asset.title,
        "description": new_asset.description,
        "owner_id": new_asset.owner_id,
        "owner_name": owner.name,
        "beneficiary_id": new_asset.beneficiary_id,
        "beneficiary_name": beneficiary.name if beneficiary else None
    }


@app.put("/assets/{asset_id}")
def update_asset(asset_id: int, asset: schemas.AssetCreate, db: Session = Depends(get_db)):
    db_asset = db.query(Asset).filter(Asset.id == asset_id).first()
    if not db_asset:
        raise HTTPException(status_code=404, detail="Asset not found")

    owner = db.query(User).filter(User.id == asset.owner_id).first()
    if not owner:
        raise HTTPException(status_code=400, detail=f"Owner with id {asset.owner_id} does not exist")

    beneficiary = None
    if asset.beneficiary_id not in (None, 0):
        beneficiary = db.query(User).filter(User.id == asset.beneficiary_id).first()
        if not beneficiary:
            raise HTTPException(
                status_code=400,
                detail=f"Beneficiary with id {asset.beneficiary_id} does not exist"
            )

    db_asset.title = asset.title
    db_asset.description = asset.description
    db_asset.owner_id = asset.owner_id
    db_asset.beneficiary_id = asset.beneficiary_id
    db.commit()
    db.refresh(db_asset)
    return db_asset


@app.delete("/assets/{asset_id}")
def delete_asset(asset_id: int, db: Session = Depends(get_db)):
    db_asset = db.query(Asset).filter(Asset.id == asset_id).first()
    if not db_asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    db.delete(db_asset)
    db.commit()
    return {"message": f"Asset {asset_id} deleted successfully"}
