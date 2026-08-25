from fastapi import FastAPI, Query, HTTPException # to standardize the error
import uvicorn
from models import MenuItem, MenuResponse
from data import menu_items
# app = FastAPI()

app = FastAPI(
    title="Chai point menu API",
    description="Read only menu API for kiosk displays and mobile app"

)
@app.get("/")
def read_root():
    return {"message": "welcome to chai point menu API",
            "status": "healthy"}

@app.get("/menu", response_model=MenuResponse)
def get_menu(category: str | None = Query(None, description="Filter bay chai, snack or combo") ):
    if category:
        filtered = [item for item in menu_items if item["category"]== category.lower()]
        if not filtered:
            raise HTTPException(status_code=404, detail=f"no item found in category: {category}")
        return MenuResponse(count=len(filtered), items=filtered)
    return MenuResponse(count=len(menu_items), items=menu_items)


#new endpoint with id
@app.get("/menu/{item_id}", response_model=MenuItem)
def get_item(item_id: int):
    for item in menu_items:
        if item["id"] == item_id:
            return item
    raise HTTPException(status_code=404, detail=f"Menu item with id: {item_id} not found")










# if __name__ == "__main__":
#     uvicorn.run("main:app", host="127.0.0.1",port="8000", reload=True)