from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models.recipe import (Recipe, Ingredient, RecipeIngredient, RecipeStep)
from app.schemas.recipe import RecipeCreate

class RecipeEngine:

    @staticmethod
    def create_recipe(db:Session, recipe_data: RecipeCreate) -> Recipe:
        recipe_dict = recipe_data.model_dump(exclude={"ingredients", "steps"})
        recipe = Recipe(**recipe_dict)

        for ingredient_data in recipe_data.ingredients:
            ingredient = db.get(Ingredient, ingredient_data.ingredient_id)

            if ingredient is None:
                raise ValueError(f"Ingredient ID {ingredient_data.ingredient_id} does not exist.")

            recipe_ingredient = RecipeIngredient(
                ingredient = ingredient,
                quantity = ingredient_data.quantity,
                unit = ingredient_data.unit,
                notes = ingredient_data.notes
            )

            recipe.ingredients.append(recipe_ingredient)

        for step_data in recipe_data.steps:
            recipe_step = RecipeStep(
                step_number = step_data.step_number,
                instruction = step_data.instruction
            )
            recipe.steps.append(recipe_step)

        try:
            db.add(recipe)
            db.commit()
            db.refresh(recipe)

            return recipe

        except Exception as e:
            db.rollback()
            raise e


    @staticmethod
    def get_recipe_by_id(db: Session, recipe_id: int) -> Recipe:
        statement = select(Recipe).options(
            joinedload(Recipe.ingredients)
            .joinedload(RecipeIngredient.ingredient),
            joinedload(Recipe.steps)
        ).where(Recipe.id == recipe_id)

        return db.execute(statement).unique().scalar_one_or_none()

    @staticmethod
    def get_all_recipes(db: Session, skip:int=0, limit:int=20):
        statement = (
            select(Recipe).where(Recipe.is_active ==True).offset(skip).limit(limit).order_by(Recipe.name)
        )

        return db.execute(statement).scalars().all()

    @staticmethod
    def search_recipes(db:Session, query: str):
        statement = (
            select(Recipe).where(
                Recipe.is_active == True,
                Recipe.name.like(f"%{query}%")
            ).order_by(Recipe.name)
        )

        return db.execute(statement).scalars().all()