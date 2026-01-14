#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
from app.data.items_db import items

#
#  ______________________


app = FastAPI()


@app.get(path="/health")
def health_check() -> dict[str, str]:
    return {"Status": "OK"}


@app.get(path="/items")
def get_items() -> list[dict[str, int | str]]:
    return items


@app.get(path="/items/{item_id}")
def get_item(item_id: int) -> dict[str, int | str] | dict[str, str]:
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}


@app.post(path="/items")
def create_item(item: dict[str, int | str]) -> dict[str, int | str]:
    items.append(item)
    return item


# if __name__ == "__main__":
#     main()
