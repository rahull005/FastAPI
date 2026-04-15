from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str


class Patient(BaseModel):
    name: str
    age: int
    gender: str
    address: Address                  #here if we able to accsess this model(Address) means its already validated


address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'gender': 'male', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)

print("Age = ",patient1.age)
print("Address = ",patient1.address)

temp = patient1.model_dump(include={'name', 'age'})
full_model = patient1.model_dump()

print("age and name by model_dump = ",temp)
print("full_model by model_dump = ",full_model)
print(type(temp))



# ====================== PYDANTIC model_dump() NOTES ======================

# 🔹 What is model_dump()?
# model_dump() is used to convert a Pydantic model → Python dictionary

# 👉 Think:
# Pydantic Object → dict (JSON-ready)

# -----------------------------------------------------------------------------

# 🔹 Basic Usage

# temp = patient1.model_dump()

# 👉 Converts entire model into dictionary

# Example Output:
# {
#   'name': 'nitish',
#   'age': 35,
#   'gender': 'male',
#   'address': {
#       'city': 'gurgaon',
#       'state': 'haryana',
#       'pin': '122001'
#   }
# }

# -----------------------------------------------------------------------------

# 🔹 Why we use model_dump()?

# - To send data as JSON (API response)
# - To store in database
# - To serialize data
# - To convert object → dict for processing

# -----------------------------------------------------------------------------

# 🔹 include → Select specific fields

# temp = patient1.model_dump(include={'name', 'age'})

# 👉 Output:
# {'name': 'nitish', 'age': 35}






# ====================== PYDANTIC NESTED MODELS NOTES ======================

# 🔹 What are Nested Models?
# Nested models mean:
# 👉 One Pydantic model is used as a field inside another model

# Example:
# class Patient(BaseModel):
#     address: Address

# 👉 Here, Address is a separate model used inside Patient

# -----------------------------------------------------------------------------

# 🔹 Why use Nested Models?
# - To represent structured / hierarchical data
# - To keep code clean and modular
# - To validate complex JSON (real-world APIs)
# - To reuse models (Address can be used in many places)

# -----------------------------------------------------------------------------

# 🔹 How it works internally

# patient1 = Patient(**patient_dict)

# 👉 Steps:
# 1. Pydantic sees "address: Address"
# 2. It checks if value is:
#     ✔ dict → converts into Address model
#     ✔ Address object → uses directly
# 3. Validates all Address fields (city, state, pin)
# 4. If valid → assigns Address object to patient.address

# -----------------------------------------------------------------------------

# 🔹 Important Concept

# address: Address

# 👉 Means:
# "address must follow the structure of Address model"

# If invalid:
# ❌ Error is thrown immediately

# -----------------------------------------------------------------------------

# 🔹 Accessing Nested Data

# print(patient1.address)

# 👉 Output:
# Address(city='gurgaon', state='haryana', pin='122001')

# Access inner fields:
# patient1.address.city
# patient1.address.state

# -----------------------------------------------------------------------------

# 🔹 Input Flexibility (VERY IMPORTANT)

# You can pass:

# 1. Dictionary
# 'address': {'city': 'gurgaon', ...}

# OR

# 2. Address object
# address1 = Address(...)
# 'address': address1

# 👉 Both work the same

# -----------------------------------------------------------------------------

# 🔹 model_dump with Nested Models

# temp = patient1.model_dump(include={'name', 'age'})

# 👉 Returns only selected fields:
# {'name': 'nitish', 'age': 35}

# Full dump:
# patient1.model_dump()

# 👉 Output:
# {
#   'name': 'nitish',
#   'age': 35,
#   'gender': 'male',
#   'address': {
#       'city': 'gurgaon',
#       'state': 'haryana',
#       'pin': '122001'
#   }
# }

# -----------------------------------------------------------------------------

# 🔹 Nested Include Example

# patient1.model_dump(include={
#     'name',
#     'address': {'city'}
# })

# 👉 Output:
# {'name': 'nitish', 'address': {'city': 'gurgaon'}}

# -----------------------------------------------------------------------------

# 🔹 Validation Flow

# 1. Validate Patient fields
# 2. Detect nested Address
# 3. Validate Address fields separately
# 4. Combine into final object

# 👉 If ANY nested field fails → whole model fails

# -----------------------------------------------------------------------------

# 🔹 When to use Nested Models?

# ✅ Use when:
# - API request has nested JSON
# - Data is structured (user → address → location)
# - You want reusable components

# ❌ Avoid when:
# - Flat/simple data
# - No hierarchical structure

# -----------------------------------------------------------------------------

# 🔹 Real-World Example

# {
#   "name": "Rahul",
#   "age": 25,
#   "address": {
#       "city": "Hyderabad",
#       "state": "Telangana"
#   }
# }

# 👉 Perfect use case for nested models

# -----------------------------------------------------------------------------

# 🔹 Key Advantages

# ✔ Automatic nested validation
# ✔ Clean structure
# ✔ Reusable models
# ✔ Works perfectly with FastAPI

# -----------------------------------------------------------------------------

# 🔹 Summary

# Nested Models = "Model inside another model for structured validation"

# ============================================================================