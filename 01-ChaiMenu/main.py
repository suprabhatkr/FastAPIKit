from fastapi import FastAPI, Query, HTTPException
import uvicorn

from models import MenuItem, MenuResponse
from data import menu_items

app = FastAPI(
    title="Chai Point menu API",
    description="Ready only menu API for kiosk displays"
)

@app.get("/")
def root():
    return {"message": "Welcome to Chai Point menu API"}

#/menu => path
#/menu?category=chai&available=true handled by Query
@app.get("/menu", response_model=MenuResponse) # here this method is dependent on MenuResponse, it is DI(Dependency Injection)
def get_menu(
        category: str | None = Query(None, description="filter by chai | snacks | coffee"),
        available: bool | None = Query(None, description="true or false")
):
    if category:
        filtered = [item for item in menu_items if item['category'] == category.lower()]
        if not filtered:
            raise HTTPException(status_code=404, detail=f"Not found in category : {category}")
        return MenuResponse(count=len(filtered), items=filtered)
    return MenuResponse(count=len(menu_items), items=menu_items)

@app.get("/menu/{item_id}", response_model=MenuItem)
def get_item(item_id: int):
    for item in menu_items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail=f"item with id {item_id} not found")

if __name__ == "__main__":
    uvicorn.run("main:app", port=8000)