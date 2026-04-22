from fastapi import APIRouter, HTTPException
from app.models import CreateBillRequest
from app.database import supabase

router = APIRouter()


@router.post("/create-bill")
def create_bill(payload: CreateBillRequest):
    """
    Creates a bill:
    1. Find or create the customer
    2. Create the bill record
    3. Insert all bill items
    4. Return the created bill with items
    """
    try:
        # --- Step 1: Find existing customer by phone, or create new one ---
        existing = supabase.table("customers").select("id").eq("phone", payload.phone).execute()

        if existing.data:
            customer_id = existing.data[0]["id"]
        else:
            new_customer = supabase.table("customers").insert({
                "name": payload.customer_name,
                "phone": payload.phone
            }).execute()
            customer_id = new_customer.data[0]["id"]

        # --- Step 2: Calculate total on the backend (price * quantity per item) ---
        total = round(sum(p.price * p.quantity for p in payload.products), 2)

        # --- Step 3: Create the bill ---
        new_bill = supabase.table("bills").insert({
            "customer_id": customer_id,
            "date": payload.date,
            "total_amount": total
        }).execute()
        bill_id = new_bill.data[0]["id"]

        # --- Step 4: Insert all bill items ---
        items = [{"bill_id": bill_id, "product_name": p.name, "price": p.price, "quantity": p.quantity} for p in payload.products]
        supabase.table("bill_items").insert(items).execute()

        return {
            "success": True,
            "bill_id": bill_id,
            "customer_id": customer_id,
            "total": total
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/bills")
def get_all_bills():
    """Returns all bills with customer info and items."""
    try:
        bills = supabase.table("bills").select(
            "id, date, total_amount, customers(name, phone), bill_items(product_name, price, quantity)"
        ).order("id", desc=True).execute()
        return bills.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/bill/{bill_id}")
def get_bill(bill_id: int):
    """Returns a specific bill by ID."""
    try:
        result = supabase.table("bills").select(
            "id, date, total_amount, customers(name, phone), bill_items(product_name, price, quantity)"
        ).eq("id", bill_id).execute()

        if not result.data:
            raise HTTPException(status_code=404, detail="Bill not found")

        return result.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
