from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str = 'Male'
    age: int
    address: Address

address_dict = {'city': 'gurgaon', 'state': 'haryana', 'pin': '122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)

include = patient1.model_dump(include={'name','age'})
exclude = patient1.model_dump(exclude={'name','age'})   #model_dump gives dictionary


#for json
for_json = patient1.model_dump_json()

excludeUnset = patient1.model_dump(exclude_unset=True)

print("The include, includes the params that we pass as shown in code : ",include)
print("The exclude, exclude the params that we pass as shown in code : ",exclude)
print("This if from model_dump_json gives as json but when we see the type it shows as str",for_json)

print("exclude_unset → Only include user-provided fields and doesn't show other fields")

print("Type of includes = ",type(include))
print("Type of for_json (variable) = ",type(for_json))





# ====================== PYDANTIC model_dump() (ADVANCED USAGE) ======================

# 🔹 What is happening in this code?

# You created:
# 1. Address model
# 2. Patient model (with nested Address)
# 3. Patient object (patient1)

# Then you are using model_dump() with different options:
#   ✔ include
#   ✔ exclude
#   ✔ exclude_unset

# -----------------------------------------------------------------------------

# 🔹 Default Behavior

# patient1 = Patient(**patient_dict)

# Input:
# {
#   'name': 'nitish',
#   'age': 35,
#   'address': Address(...)
# }

# gender is NOT provided → so default is used:
# gender = 'Male'

# -----------------------------------------------------------------------------

# 🔹 include → Select ONLY specific fields

# include = patient1.model_dump(include={'name','age'})

# 👉 Output:
# {'name': 'nitish', 'age': 35}

# 👉 Only returns fields mentioned in include
# 👉 Ignores all other fields (gender, address)

# -----------------------------------------------------------------------------

# 🔹 exclude → Remove specific fields

# exclude = patient1.model_dump(exclude={'name','age'})

# 👉 Output:
# {
#   'gender': 'Male',
#   'address': {
#       'city': 'gurgaon',
#       'state': 'haryana',
#       'pin': '122001'
#   }
# }

# 👉 Removes name and age
# 👉 Returns remaining fields

# -----------------------------------------------------------------------------

# 🔹 exclude_unset → Only include user-provided fields

# excludeUnset = patient1.model_dump(exclude_unset=True)

# 👉 Output:
# {
#   'name': 'nitish',
#   'age': 35,
#   'address': {...}
# }

# 👉 'gender' is NOT included
# 👉 Because it was NOT explicitly provided by user
# 👉 It was a default value

# -----------------------------------------------------------------------------

# 🔹 Important Concept

# Field types:
# 1. Set fields → provided by user
# 2. Unset fields → default values

# exclude_unset=True:
# 👉 includes ONLY set fields
# 👉 excludes default values

# -----------------------------------------------------------------------------

# 🔹 Nested Model Behavior

# address: Address

# 👉 model_dump automatically converts nested model into dict

# Example:
# address → {
#   'city': 'gurgaon',
#   'state': 'haryana',
#   'pin': '122001'
# }

# 👉 No manual conversion needed

# -----------------------------------------------------------------------------

# 🔹 Overwriting Variable Issue (IMPORTANT)

# include = temp = ...
# exclude = temp = ...

# 👉 'temp' gets overwritten multiple times
# 👉 Final value of temp = last assignment only

# Better practice:
# include_data = ...
# exclude_data = ...

# -----------------------------------------------------------------------------

# 🔹 type(temp)

# print(type(temp))

# 👉 Output:
# <class 'dict'>

# 👉 model_dump always returns dictionary

# -----------------------------------------------------------------------------

# 🔹 When to use each?

# include:
# 👉 When you want only specific fields (API response filtering)

# exclude:
# 👉 When you want to remove sensitive fields

# exclude_unset:
# 👉 When you want only user input (ignore defaults)

# -----------------------------------------------------------------------------

# 🔹 Real-World Use Cases

# include:
# 👉 Return limited fields in API (performance + security)

# exclude:
# 👉 Remove passwords, sensitive info

# exclude_unset:
# 👉 PATCH APIs (update only provided fields)

# -----------------------------------------------------------------------------

# 🔹 Summary

# model_dump() options:
# ✔ include → pick fields
# ✔ exclude → remove fields
# ✔ exclude_unset → ignore default values

# model_dump() = "Flexible way to convert model → dict with full control"

# ============================================================================