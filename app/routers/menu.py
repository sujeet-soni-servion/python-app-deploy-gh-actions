from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.models import models

router = APIRouter(prefix="/menu", tags=["menu"])

menu: dict[int, models.MenuItem] = {
    1: models.MenuItem(name="Chocolate Cake", price=18.0),
    2: models.MenuItem(name="Sourdough Loaf", price=7.0),
}
next_id = 3


def pagination(skip: int = 0, limit: int = 2):
    return {"skip": skip, "limit": limit}


PageDep = Annotated[dict, Depends(pagination)]


def get_item_or_404(item_id: int):
    item = menu.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Menu item not found")
    return item


ItemDep = Annotated[dict, Depends(get_item_or_404)]


@router.get("/")
def list_menu(page: PageDep):
    items = list(menu.values())
    return items[page["skip"] : page["skip"] + page["limit"]]


@router.get("/{item_id}")
def read_item(item: ItemDep):
    return item


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_item(item: models.MenuItem):
    global next_id
    menu[next_id] = item
    next_id += 1
    return {"id": next_id - 1, **item.model_dump()}


@router.put("/{item_id}")
def replace_item(item_id: int, item: models.MenuItem):
    if item_id not in menu:
        raise HTTPException(status_code=404, detail="Menu item not found")
    menu[item_id] = item
    return item


@router.patch("/{item_id}")
def update_item(item_id: int, changes: models.MenuItemUpdate):
    if item_id not in menu:
        raise HTTPException(status_code=404, detail="Menu item not found")
    menu[item_id] = menu[item_id].model_copy(update=changes.model_dump(exclude_unset=True))
    return menu[item_id]


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    if item_id not in menu:
        raise HTTPException(status_code=404, detail="Menu item not found")
    del menu[item_id]
