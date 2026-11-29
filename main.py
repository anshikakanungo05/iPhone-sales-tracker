from typing import Optional

from fastapi import FastAPI, HTTPException

from .schemas import SaleCreate, SaleUpdate

from .crud import (
    create_sale,
    get_all_sales,
    get_sale_by_id,
    update_sale,
    delete_sale,
    get_sales_statistics
)


app = FastAPI(
    title="iPhone Sales Tracker API",
    description="REST API for tracking iPhone sales",
    version="1.0.0"
)


# HOME
@app.get("/")
def home():
    return {
        "message": "iPhone Sales Tracker API is running"
    }


# CREATE SALE
@app.post("/sales")
def add_sale(sale: SaleCreate):

    result = create_sale(sale)

    return {
        "id": result[0],
        "customer_name": result[1],
        "phone_model": result[2],
        "color": result[3],
        "storage_gb": result[4],
        "price": result[5],
        "sale_date": result[6],
        "store_location": result[7],
        "created_at": result[8]
    }


# GET ALL SALES
@app.get("/sales")
def get_sales(phone_model: Optional[str] = None):

    results = get_all_sales(phone_model)

    return [
        {
            "id": row[0],
            "customer_name": row[1],
            "phone_model": row[2],
            "color": row[3],
            "storage_gb": row[4],
            "price": row[5],
            "sale_date": row[6],
            "store_location": row[7],
            "created_at": row[8]
        }
        for row in results
    ]


# GET SALE STATISTICS
# IMPORTANT: This must come BEFORE /sales/{sale_id}
@app.get("/sales/stats")
def sales_statistics():

    basic_stats, popular_model = get_sales_statistics()

    return {
        "total_sales_count": basic_stats[0],
        "total_revenue": basic_stats[1],
        "most_popular_phone_model": (
            popular_model[0] if popular_model else None
        ),
        "average_sale_price": basic_stats[2]
    }


# GET SALE BY ID
@app.get("/sales/{sale_id}")
def get_sale(sale_id: int):

    result = get_sale_by_id(sale_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    return {
        "id": result[0],
        "customer_name": result[1],
        "phone_model": result[2],
        "color": result[3],
        "storage_gb": result[4],
        "price": result[5],
        "sale_date": result[6],
        "store_location": result[7],
        "created_at": result[8]
    }


# UPDATE SALE
@app.put("/sales/{sale_id}")
def update_existing_sale(sale_id: int, sale: SaleUpdate):

    result = update_sale(sale_id, sale)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    return {
        "id": result[0],
        "customer_name": result[1],
        "phone_model": result[2],
        "color": result[3],
        "storage_gb": result[4],
        "price": result[5],
        "sale_date": result[6],
        "store_location": result[7],
        "created_at": result[8]
    }


# DELETE SALE
@app.delete("/sales/{sale_id}")
def delete_existing_sale(sale_id: int):

    result = delete_sale(sale_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Sale not found"
        )

    return {
        "message": "Sale deleted successfully",
        "id": result[0]
    }