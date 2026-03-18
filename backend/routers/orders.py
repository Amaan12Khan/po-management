from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import uuid

router = APIRouter()
TAX_RATE = 0.05

@router.get("/")
def list_orders(db: Session = Depends(get_db)):
    orders = db.query(models.PurchaseOrder).all()
    result = []
    for o in orders:
        result.append({
            "id": o.id,
            "reference_no": o.reference_no,
            "vendor_id": o.vendor_id,
            "total_amount": float(o.total_amount),
            "status": o.status,
            "created_at": str(o.created_at)
        })
    return result

@router.post("/")
def create_order(payload: dict, db: Session = Depends(get_db)):
    try:
        items = payload.get("items", [])
        subtotal = sum(i["quantity"] * i["unit_price"] for i in items)
        total = round(subtotal * (1 + TAX_RATE), 2)

        po = models.PurchaseOrder(
            reference_no=f"PO-{uuid.uuid4().hex[:8].upper()}",
            vendor_id=payload["vendor_id"],
            total_amount=total,
            status="draft"
        )
        db.add(po)
        db.flush()

        for item in items:
            po_item = models.POItem(
                po_id=po.id,
                product_id=item["product_id"],
                quantity=item["quantity"],
                unit_price=item["unit_price"]
            )
            db.add(po_item)

        db.commit()
        db.refresh(po)
        return {
            "id": po.id,
            "reference_no": po.reference_no,
            "total_amount": total
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.patch("/{order_id}/status")
def update_status(order_id: int, body: dict, db: Session = Depends(get_db)):
    po = db.query(models.PurchaseOrder).filter_by(id=order_id).first()
    if not po:
        raise HTTPException(status_code=404, detail="Order not found")
    po.status = body["status"]
    db.commit()
    return {"status": po.status}