from typing import Annotated

from fastapi import Depends


def get_db():
    print("opening database connection")
    db = {"connected": True}
    try:
        yield db
    finally:
        print("closing database connection")


DbDep = Annotated[dict, Depends(get_db)]
