# to use pydantic, we need to install it first using pip,then import it,create a class and pass the BaseModel as a parameter.
from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional


class Patient(BaseModel):
    name: str
    email: EmailStr
    linkedin: Optional[AnyUrl] = None
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact: Dict[str, str]  # key is string and value is also string

    @field_validator('email')
    @classmethod
    # function for validating email domain to particular domains
    def validate_email(cls, value):
        valid_edomains = ['dbbl.com', 'brac.com']
        # spliting the given value and getting the last domain part
        domain = value.split('@')[-1]
        if domain not in valid_edomains:
            raise ValueError("Invalid email domain")
        return value

    @field_validator('name')
    @classmethod
    # making the name capitalized
    def capitalize_name(cls, value):
        return value.upper()
# model validator is used to validate more than one feild together,

    @model_validator(mode='after')
    def validate_e_contact(cls, model):
        if model.age < 18 or model.age > 60 and 'emergency' not in model.contact:
            raise ValueError(
                "Emergency contact is required for patients under 18 or over 60")
        return model


# by default the fields in the class are required.this gives data validation and error handling if the required fields are not provided or if the data types are incorrect.
patient_info = {"name": "Shiblee", "email": "shiblee@dbbl.com", "linkedin": "https://linkedin.com/in/shiblee", "age": 70, "weight": 70.5, "married": False,
                "allergies": ["peanuts", "shellfish"], "contact": {"phone": "123-456-7890", "emergency": "987-654-3210"}}

# as we have a dictionary, we need to unpack it using ** operator to pass the values to the object of the class.
patient1 = Patient(**patient_info)

# now we pass this object to the function to get the name and age of the patient.


# we are reciving the obj and saying that it is of type Patient(class)
def get_patient_info(patient1: Patient):
    print(patient1.name)
    print(patient1.age)
    print(patient1.weight)
    print(patient1.married)
    print(patient1.allergies)
    print(patient1.contact)


get_patient_info(patient1)
