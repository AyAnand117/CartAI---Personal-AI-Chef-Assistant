
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.ingredient_engine import IngredientEngine
from app.schemas.recipe import IngredientCreate, IngredientResponse

router = APIRouter(prefix="/ingredients",tags=["Ingredients"])


@router.post("/", response_model=IngredientResponse, status_code=201)
def create_ingredient(
    ingredient_data: IngredientCreate,
    db: Session = Depends(get_db)
):
    try:
        return IngredientEngine.create_ingredient(db, ingredient_data)

    except ValueError as exc:
        raise HTTPException(status_code=409,detail=str(exc)) from exc


@router.get("/", response_model=list[IngredientResponse])
def get_all_ingredients(
    skip: int = 0,
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    return IngredientEngine.get_all_ingredients(db,skip=skip,limit=limit)


@router.get("/search", response_model=list[IngredientResponse])
def search_ingredients(
    query: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
):
    return IngredientEngine.search_ingredients(db,query)
