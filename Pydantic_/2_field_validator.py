#Validation on single field -> FieldValidator with custome_logic

from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')                      #for custom logic, because(the inbuilt is for gmail,but what if have to validate for @hdfc.com)
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icici.com']
        # abc@gmail.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

        return "Email is valid"
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')
    print(patient.email)

patient_info = {'name':'nitish', 'email':'abc@icici.com', 'age': '30', 'weight': 75.2, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info) # validation -> type coercion

update_patient_data(patient1)










# ====================== PYDANTIC FIELD VALIDATOR NOTES ======================

# 🔹 What is @field_validator?
# @field_validator is used to add CUSTOM validation logic to specific fields.
# It allows you to:
#   ✔ Modify values
#   ✔ Validate conditions
#   ✔ Raise errors if data is invalid

# -----------------------------------------------------------------------------

# 🔹 Why use field_validator?
# - Built-in validations (Field, EmailStr) are limited
# - For business rules (e.g., only company emails allowed)
# - For transforming data (e.g., name → uppercase)
# - For advanced validation logic

# -----------------------------------------------------------------------------

# 🔹 Basic Syntax

# @field_validator('field_name')
# @classmethod
# def function_name(cls, value):
#     # validation logic
#     return value

# 👉 Runs automatically when model is created

# -----------------------------------------------------------------------------

# 🔹 Example 1: Email Domain Validation

# @field_validator('email')
# def email_validator(cls, value):

# 👉 Input: abc@icici.com
# 👉 Extract domain → icici.com
# 👉 Check allowed domains

# If invalid:
# raise ValueError('Not a valid domain')

# 👉 Stops object creation if condition fails

# -----------------------------------------------------------------------------

# 🔹 Example 2: Data Transformation

# @field_validator('name')
# def transform_name(cls, value):
#     return value.upper()

# 👉 Converts "nitish" → "NITISH"
# 👉 This is transformation, not validation

# -----------------------------------------------------------------------------

# 🔹 Example 3: Numeric Validation

# @field_validator('age', mode='after')
# def validate_age(cls, value):

# 👉 mode='after' means:
# validation runs AFTER type conversion

# Example:
# input "30" → converted to int 30 → then validated

# Condition:
# if 0 < age < 100 → valid
# else → raise error

# -----------------------------------------------------------------------------

# 🔹 Modes in field_validator

# 1. mode='before'
# 👉 Runs BEFORE type conversion
# 👉 Input is raw data (e.g., "30" as string)

# 2. mode='after' (most common)
# 👉 Runs AFTER conversion
# 👉 Input is proper type (int, float, etc.)

# Default = 'after'

# -----------------------------------------------------------------------------

# 🔹 Important Behavior

# 👉 Validators run automatically when:
# patient = Patient(**data)

# 👉 If ANY validator fails:
# ❌ Object is NOT created
# ❌ Error is raised immediately

# -----------------------------------------------------------------------------

# 🔹 Order of Execution

# 1. Type validation (int, float, EmailStr)
# 2. Field() constraints (gt, lt, etc.)
# 3. field_validator (custom logic)

# -----------------------------------------------------------------------------

# 🔹 What happens in your code?

# 1. Input data is passed
# 2. age "30" → converted to int 30
# 3. email validated (EmailStr + custom domain check)
# 4. name transformed → uppercase
# 5. age checked (0 < age < 100)
# 6. If all pass → object created
# 7. Passed safely to function

# -----------------------------------------------------------------------------

# 🔹 When to use field_validator?

# ✅ Use when:
# - Custom business rules (email domain, password rules)
# - Data transformation (uppercase, trimming spaces)
# - Cross-field logic (advanced cases)

# ❌ Avoid when:
# - Simple constraints → use Field(gt, lt)
# - Built-in types already handle it (EmailStr, AnyUrl)

# -----------------------------------------------------------------------------

# 🔹 Key Advantages

# ✔ Custom validation logic
# ✔ Clean and reusable
# ✔ Runs automatically
# ✔ Prevents invalid data entry

# -----------------------------------------------------------------------------

# 🔹 Summary

# field_validator = "Custom rules + transformation layer on top of Pydantic validation"

# ============================================================================
