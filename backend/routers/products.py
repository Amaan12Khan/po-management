from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models

router = APIRouter()

@router.get("/")
def list_products(db: Session = Depends(get_db)):
    products = db.query(models.Product).all()
    result = []
    for p in products:
        result.append({
            "id": p.id,
            "name": p.name,
            "sku": p.sku,
            "unit_price": float(p.unit_price),
            "stock_level": p.stock_level,
            "category": p.category
        })
    return result

@router.post("/")
def create_product(body: dict, db: Session = Depends(get_db)):
    try:
        p = models.Product(
            name=body["name"],
            sku=body["sku"],
            unit_price=body["unit_price"],
            stock_level=body.get("stock_level", 0),
            category=body.get("category")
        )
        db.add(p)
        db.commit()
        db.refresh(p)
        return {"id": p.id, "name": p.name, "sku": p.sku}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/auto-description")
async def auto_description(body: dict):
    try:
        import google.generativeai as genai
        genai.configure(api_key="YOUR_GEMINI_API_KEY")
        model = genai.GenerativeModel("gemini-pro")
        prompt = f"Write a professional 2-sentence marketing description for a product called '{body['name']}'."
        response = model.generate_content(prompt)
        return {"description": response.text}
    except Exception:
        return {"description": f"{body['name']} — a reliable, high-quality product built for performance."}