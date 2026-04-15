from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Nitish', 'Amit'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'nitish', 'email':'abc@gmail.com', 'linkedin_url':'http://linkedin.com/1322', 'age': '30', 'weight': 75.2,'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)








# ====================== PYDANTIC NOTES (USE THIS AS COMMENT) ======================

# 🔹 What is Pydantic?
# Pydantic is a data validation + parsing library.
# It ensures that incoming data (API request, JSON, user input) is:
#   ✔ Correct type
#   ✔ Valid format
#   ✔ Within constraints
# It also auto-converts data types when possible.

# -----------------------------------------------------------------------------

# 🔹 Why we use Pydantic?
# - To validate user input (especially in APIs like FastAPI)
# - To avoid manual validation (clean + less code)
# - To enforce data rules (age > 0, valid email, etc.)
# - To auto-convert data (e.g., "30" → 30)
# - To generate API docs automatically (FastAPI)

# -----------------------------------------------------------------------------

# 🔹 BaseModel
# class Patient(BaseModel):
# 👉 Any class that inherits BaseModel becomes a validated data model.
# 👉 It checks all fields when object is created.

# -----------------------------------------------------------------------------

# 🔹 Field() usage
# Field() is used to add validations + metadata to fields

# Example:
# age: int = Field(gt=0, lt=120)
# 👉 age must be > 0 and < 120

# weight: Annotated[float, Field(gt=0, strict=True)]
# 👉 must be float, strictly (no conversion from string -> if the input data incase of string)

# name: Annotated[str, Field(max_length=50, ...)]
# 👉 string max length 50 + metadata for docs

# -----------------------------------------------------------------------------

# 🔹 Annotated (Modern way)
# Annotated[type, Field(...)]
# 👉 separates type and validation cleanly
# 👉 recommended in latest Python + Pydantic

# -----------------------------------------------------------------------------

# 🔹 Built-in Types
# email: EmailStr
# 👉 validates proper email format

# linkedin_url: AnyUrl
# 👉 validates valid URL

# -----------------------------------------------------------------------------

# 🔹 Optional Fields
# allergies: Optional[List[str]]
# 👉 field can be None or list

# married: bool = None
# 👉 default value if not provided

# -----------------------------------------------------------------------------

# 🔹 Complex Types
# contact_details: Dict[str, str]
# 👉 expects dictionary with string keys & values

# allergies: List[str]
# 👉 expects list of strings

# -----------------------------------------------------------------------------

# 🔹 Data Conversion (Important Concept)
# Input:
# age = "30" (string)

# Pydantic automatically converts:
# "30" → 30 (int)

# 👉 This is called type coercion

# BUT:
# strict=True → disables conversion

# -----------------------------------------------------------------------------

# 🔹 Object Creation
# patient1 = Patient(**patient_info)

# 👉 ** unpacks dictionary into model
# 👉 validation happens here
# 👉 if invalid → raises error

# -----------------------------------------------------------------------------

# 🔹 Accessing Data
# patient.name
# patient.age

# 👉 works like normal Python object

# -----------------------------------------------------------------------------

# 🔹 Function Usage
# def update_patient_data(patient: Patient):

# 👉 ensures only valid Patient object is passed
# 👉 acts like type-safe input

# -----------------------------------------------------------------------------

# 🔹 When to use Pydantic?

# ✅ Use when:
# - Building APIs (FastAPI)
# - Handling JSON data
# - Validating user input
# - Working with external data (DB, APIs)

# ❌ Not needed when:
# - Simple scripts
# - No validation required
# - Internal trusted data only

# -----------------------------------------------------------------------------

# 🔹 What happens in your code?

# 1. patient_info dict is passed
# 2. Pydantic validates all fields
# 3. Converts age "30" → 30
# 4. Checks email & URL format
# 5. Ensures weight > 0
# 6. Creates Patient object
# 7. Passes to function safely

# -----------------------------------------------------------------------------

# 🔹 Key Advantage Summary

# ✔ Automatic validation
# ✔ Clean code (no if-else checks)
# ✔ Type safety
# ✔ Auto conversion
# ✔ FastAPI integration

# ==============================================================================
