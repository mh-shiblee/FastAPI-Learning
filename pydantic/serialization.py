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

temp = patient1.model_dump()  # this makes the full pydatic model into a dictionary
print(temp)
print(type(temp))

# this makes the full pydantic model into a json string
temp1 = patient1.model_dump_json()
print(temp1)
print(type(temp1))


# this make a dictionary with specified fields only
temp = patient1.model_dump(include={'name', 'age'})
print(temp)
print(type(temp))


# this means all fields except the specified ones will be included in the dictionary
temp = patient1.model_dump(exclude={'name', 'age'})
print(temp)
print(type(temp))
