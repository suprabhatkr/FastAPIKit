from fastapi import FastAPI
from fastapi import Request
import uvicorn

app = FastAPI(
    title = "My First API",
    version = "0.0.1",
    description = "This is my first API",
    docs_url = "/docs",
    redoc_url = "/redoc",
    openapi_url = "/openapi.json"
)

@app.get("/")
async def root():
    """This is the root of the API"""
    return {"message": "Hello, World!", "status_code": 200}

@app.get("/about")
async def about():
    """This contains metadata"""
    return {"message": "This is the about page", "status_code": 200}

@app.get("/list")
def list_of_info():
    """List of information"""
    return {
        "all_list": [
            {"id":1, "status":"ongoing", "message":"process ongoing"},
            {"id":2, "status":"received", "message":"received id 2"},
            {"id":3, "status":"processing", "message":"processing the item"}
        ]
    }

@app.get("/list/status")
def list_status():
    """Item status"""
    return {
        "total_today": 3_42,
        "top_status": "processing"
    }

@app.get("/debug/request-info")
async def request_info(request: Request):
    """inspect raw request object"""
    return {
        "method":request.method,
        "url": str(request.url),
        "headers": dict(request.headers),
        "path_params": request.path_params,
        "query_params": dict(request.query_params),
    }

@app.get(
    "/list/active",
    summary = "Get active status item",
    description="it is in active either ongoing or being prepared",
    tags=["active"],
    response_description="List of active status item object",
    deprecated=False
)
def get_active_items():
    """List of active items"""
    return {
        "active_orders": [
            {"id": 1, "status": "ongoing", "message": "process ongoing"},
            {"id": 3, "status": "processing", "message": "processing the item"}
        ]
    }

@app.get("/list/item-name", tags=["item"])
def get_item_name():
    """Returns item name"""
    return ["item1", "item2", "item3"]

@app.get("list/item-data", tags=["item"])
def get_item_data():
    """return data related to items"""
    return ["item1-data", "item2-data", "item3-data"]

if __name__ == "__main__":
    uvicorn.run("firstProgram:app", host="0.0.0.0", port=8000, reload=True)