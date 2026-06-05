from pydantic import BaseModel


class Address(BaseModel):
    h_no: int
    street: str
    city: str
    district: str
    zip_code: int


class Patient(BaseModel):
    name: str
    age: int
    gender: str
    address: Address


address_dict = {
    "h_no": 123,
    "street": "Main Street",
    "city": "Springfield",
    "district": "Central",
    "zip_code": 12345
}

address1 = Address(**address_dict)

patient_dict = {
    "name": "John Doe",
    "age": 30,
    "gender": "Male",
    "address": address_dict
}

patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address.city)
print(patient1.address.zip_code)
