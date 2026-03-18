from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models

router = APIRouter()

@router.get("/")
def list_vendors(db: Session = Depends(get_db)):
    vendors = db.query(models.Vendor).all()
    result = []
    for v in vendors:
        result.append({
            "id": v.id,
            "name": v.name,
            "contact": v.contact,
            "rating": float(v.rating) if v.rating else None
        })
    return result

@router.post("/")
def create_vendor(body: dict, db: Session = Depends(get_db)):
    try:
        v = models.Vendor(
            name=body["name"],
            contact=body.get("contact"),
            rating=body.get("rating")
        )
        db.add(v)
        db.commit()
        db.refresh(v)
        return {"id": v.id, "name": v.name, "contact": v.contact}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))