from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float # kg
    height: float # mtr
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi



def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('BMI', patient.bmi)
    print('updated')

patient_info = {'name':'nitish', 'email':'abc@icici.com', 'age': '65', 'weight': 75.2, 'height': 1.72, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462', 'emergency':'235236'}}

patient1 = Patient(**patient_info) 

update_patient_data(patient1)






# ====================== PYDANTIC COMPUTED FIELD NOTES ======================

# 🔹 What is computed_field?
# computed_field is used to create DERIVED fields
# 👉 These fields are NOT provided in input
# 👉 They are calculated from existing fields

# -----------------------------------------------------------------------------

# 🔹 Why use computed_field?
# Use it when:
#   ✔ You want calculated values (BMI, total_price, etc.)
#   ✔ Avoid storing redundant data
#   ✔ Keep logic inside model (clean design)

# -----------------------------------------------------------------------------

# 🔹 Syntax

# @computed_field
# @property
# def field_name(self) -> return_type:

# 👉 Must use @property
# 👉 Works like a read-only attribute

# -----------------------------------------------------------------------------

# 🔹 Your Example

# @computed_field
# @property
# def bmi(self) -> float:

# 👉 BMI is NOT passed in input
# 👉 It is calculated using:
# bmi = weight / (height^2)

# -----------------------------------------------------------------------------

# 🔹 Formula Used

# bmi = round(self.weight / (self.height ** 2), 2)

# Example:
# weight = 75.2 kg
# height = 1.72 m

# BMI = 75.2 / (1.72^2) = ~25.42

# -----------------------------------------------------------------------------

# 🔹 Flow in Your Code

# Input:
# {
#   'weight': 75.2,
#   'height': 1.72
# }

# Steps:
# 1. Pydantic validates all fields
# 2. Object is created
# 3. When patient.bmi is accessed:
#    👉 computed_field runs
#    👉 calculates BMI dynamically

# -----------------------------------------------------------------------------

# 🔹 Important Behavior

# ✔ bmi is NOT stored in input
# ✔ bmi is computed every time accessed
# ✔ behaves like normal attribute (patient.bmi)

# -----------------------------------------------------------------------------

# 🔹 Output in Your Code

# print('BMI', patient.bmi)

# 👉 Output:
# BMI 25.42

# -----------------------------------------------------------------------------

# 🔹 Key Difference

# Normal Field:
# 👉 Provided by user input

# computed_field:
# 👉 Calculated internally

# -----------------------------------------------------------------------------

# 🔹 When to use computed_field?

# ✅ Use when:
# - Derived values (BMI, total price, tax)
# - Avoid storing duplicate data
# - Keep calculations inside model

# ❌ Avoid when:
# - Value must be stored in database
# - Value is provided by user

# -----------------------------------------------------------------------------

# 🔹 Real-world Examples

# ✔ BMI (weight & height)
# ✔ total_amount = price * quantity
# ✔ full_name = first_name + last_name
# ✔ discount_price calculation

# -----------------------------------------------------------------------------

# 🔹 Advantages

# ✔ Clean code (logic inside model)
# ✔ No redundant data storage
# ✔ Always up-to-date value
# ✔ Easy access like attribute

# -----------------------------------------------------------------------------

# 🔹 Important Notes

# ✔ Always use @property with @computed_field
# ✔ Cannot assign value manually (read-only)
# ✔ Computed at runtime (not stored)

# -----------------------------------------------------------------------------

# 🔹 Final Summary

# computed_field = derived/calculated field
# 👉 Not part of input
# 👉 Calculated using existing fields
# 👉 Access like attribute (patient.bmi)

# ============================================================================
