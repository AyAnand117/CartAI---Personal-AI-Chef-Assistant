from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.recipe_engine import RecipeEngine
from app.schemas.recipe import RecipeCreate, RecipeResponse

router = APIRouter(prefix="/recipes", tags=["Recipes"])

@router.post("/", response_model = RecipeResponse, status_code=201)
def create_recipe(recipe_data: RecipeCreate, db: Session = Depends(get_db)):
    """
    Create a new recipe with ingredients and steps.
    """
    try:
        return RecipeEngine.create_recipe(db, recipe_data)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail="An error occurred while creating the recipe.")

@router.get("/", response_model=list[RecipeResponse])
def get_all_recipes(
    skip: int = 0,
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db)
    ):
    """
    Retrieve all recipes with optional pagination.
    """
    return RecipeEngine.get_all_recipes(db, skip=skip, limit=limit)

@router.get("/search", response_model=list[RecipeResponse])
def search_recipes(
    query: str = Query(..., min_length=1),
    db: Session = Depends(get_db)
    ):
    return RecipeEngine.search_recipes(db, query=query)

@router.get("/{recipe_id}", response_model=RecipeResponse)
def get_recipe(
    recipe_id: int,
    db: Session = Depends(get_db)
    ):
    recipe = RecipeEngine.get_recipe_by_id(db, recipe_id)
    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe