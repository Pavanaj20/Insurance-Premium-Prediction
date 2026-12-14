from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated

#We will make a Pydantic model and also create the new fields(feature engineering)
class User(BaseModel):
    Age: Annotated[int, Field(..., gt = 0, lt = 120, description="Age of the user:")]
    Height: Annotated[float, Field(..., gt = 0, description="Height of the user:")]
    Weight: Annotated[float, Field(..., gt = 0, description="Weight of the user:")]
    Income_LPA: Annotated[float, Field(..., gt = 0, description="Income of the user:")]
    Smoker: Annotated[Literal["Yes", "No"], Field(..., description="Whether the user is smoker:")]
    City: Annotated[str, Field(..., description="City of the user:")]
    Occupation: Annotated[Literal['Mechanical Engineer', 'Data Analyst', 'Doctor', 'Civil Engineer', 'Nurse', 'Pharmacist', 'HR Executive', 'Chartered Accountant', 'Marketing Manager', 'Shop Owner', 'Bank Officer', 'Accountant', 'Software Engineer', 'Sales Executive', 'Teacher'],
    Field(..., description="Occupation of the user:")]

# The API expects the title case input but if the user provides a non-title case the field validators will change it into title case
    @field_validator("Smoker", mode="before")
    @classmethod
    def normalize_smoker(cls, v: str) -> str:
        v = v.strip().title()
        return v

    @field_validator('City')
    @classmethod
    def normalize_city(cls, w: str) -> str:
        w = w.strip().title()
        return w

    @field_validator("Occupation", mode="before")
    @classmethod
    def normalize_occupation(cls, x: str) -> str:
        x = x.strip().title()
        return x

# To compute the fields for feature engineering process
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = self.Weight / ((self.Height / 100) ** 2)
        return bmi

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.Smoker == "Yes" and self.bmi > 30:
            return "high"
        elif self.Smoker == "Yes" or self.bmi > 27:
            return "medium"
        else:
            return "low"

    @computed_field
    @property
    def age_group(self) -> str:
            if self.Age < 25:
                return "young"
            elif self.Age < 45:
                return "middle_aged"
            elif self.Age < 60:
                return "adult"
            else:
                return "senior"

    @computed_field
    @property
    def city_tier(self) -> int:
        if self.City in ['Mumbai', 'Delhi', 'Bengaluru', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune']:
            return 1
        else:
            return 2
