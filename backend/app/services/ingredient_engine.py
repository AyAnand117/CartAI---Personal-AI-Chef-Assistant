
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.recipe import Ingredient
from app.schemas.recipe import IngredientCreate


class IngredientEngine:

    @staticmethod
    def create_ingredient(
        db: Session,
        ingredient_data: IngredientCreate
    ) -> Ingredient:

        ingredient_dict = ingredient_data.model_dump()

        # Normalize the name to prevent case-based duplicates.
        ingredient_dict["name"] = ingredient_dict["name"].strip()
        ingredient_dict["normalized_name"] = (ingredient_dict["name"].lower())

        ingredient = Ingredient(**ingredient_dict)

        try:
            db.add(ingredient)
            db.commit()
            db.refresh(ingredient)
            return ingredient

        except IntegrityError as exc:
            db.rollback()
            raise ValueError("This ingredient already exists.") from exc

        except Exception:
            db.rollback()
            raise

    @staticmethod
    def get_all_ingredients(
        db: Session,
        skip: int = 0,
        limit: int = 100
    ):

        statement = (
            select(Ingredient)
            .offset(skip)
            .limit(limit)
            .order_by(Ingredient.name)
        )

        return db.execute(statement).scalars().all()

    @staticmethod
    def search_ingredients(
        db: Session,
        query: str
    ):

        statement = (
            select(Ingredient)
            .where(Ingredient.normalized_name.ilike(f"%{query.strip().lower()}%"))
            .order_by(Ingredient.name)
        )

        return db.execute(statement).scalars().all()
