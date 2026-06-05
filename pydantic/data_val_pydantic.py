# to use pydantic, we need to install it first using pip,then import it,create a class and pass the BaseModel as a parameter.
from pydantic import BaseModel, EmailStr, AnyUrl, Field, Annotated
from typing import List, Dict, Optional


class Patient(BaseModel):
    # the name should not be more than 50 characters, if it is it will raise a validation error.
    name: str = Annotated[str, Field(max_length=50, title="Patient Name",
                                     description="The name of the patient, should not exceed 50 char.", example="John Doe")]
    email: EmailStr
    linkedin: Optional[AnyUrl] = None
    # age should be greater than 0 and less than 120, if not it will raise a validation error.
    age: int = Field(gt=0, lt=120)
    # weight should be greater than 0, if not it will raise a validation error.
    weight: float = Field(gt=0)

    # married field is optional and if not provided it will be set to None.
    married: Annotated[bool, Field(default=None, title="Marital Status",
                                   description="The marital status of the patient, can be True, False or None.")]
    # the list needs to be a string not just any list.
    allergies: Annotated[List[str], Field(default=None, max_length=5)]
    contact: Dict[str, str]  # key is string and value is also string


# by default the fields in the class are required.this gives data validation and error handling if the required fields are not provided or if the data types are incorrect.
patient_info = {"name": "Shiblee", "email": "shiblee@example.com", "linkedin": "https://linkedin.com/in/shiblee", "age": 30,            "weight": 70.5,
                "allergies": ["peanuts", "shellfish"], "contact": {"phone": "123-456-7890"}}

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
