from typing import Optional
from pydantic import BaseModel, ConfigDict, Field

#Ingredient Schemas
class IngredientBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    normalized_name: str = Field(..., min_length=1,max_length=120)
    category: Optional[str] = None
    default_unit: str = "g"

class IngredientCreate(IngredientBase):
    name: str = Field(..., min_length=1, max_length=120)
    category: Optional[str] = None
    default_unit: str = "g"

class IngredientResponse(IngredientBase):
    id : int
    model_config = ConfigDict(from_attributes=True)

# Recipe Ingredient Schemas
class RecipeIngredientBase(BaseModel):
    ingredient_id: int
    quantity: float = Field(..., gt=0)
    unit: str 
    notes: Optional[str] = None

class RecipeIngredientCreate(RecipeIngredientBase):
    pass

class RecipeIngredientResponse(RecipeIngredientBase):
    id: int
    ingredient: IngredientResponse
    model_config = ConfigDict(from_attributes=True)


# Recipe Step Schemas
class RecipeStepBase(BaseModel):
    step_number: int = Field(..., ge=1)
    instruction: str = Field(..., min_length=1)


class RecipeStepCreate(RecipeStepBase):
    pass


class RecipeStepResponse(RecipeStepBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# Recipe schemas
class RecipeBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    slug: str = Field(..., min_length=2, max_length=180)
    description: Optional[str] = None

    cuisine: str = "Indian"
    category: Optional[str] = None

    prep_time_minutes: int = Field(0, ge=0)
    cook_time_minutes: int = Field(0, ge=0)
    default_servings: int = Field(2, gt=0)

    difficulty: str = "Easy"
    image_url: Optional[str] = None


class RecipeCreate(RecipeBase):
    ingredients: list[RecipeIngredientCreate] = Field(
        default_factory=list
    )
    steps: list[RecipeStepCreate] = Field(
        default_factory=list
    )


class RecipeResponse(RecipeBase):
    id: int
    is_active: bool

    ingredients: list[RecipeIngredientResponse] = Field(
        default_factory=list
    )
    steps: list[RecipeStepResponse] = Field(
        default_factory=list
    )

    model_config = ConfigDict(from_attributes=True)