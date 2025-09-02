from typing import TypedDict

class PersonalDetails(TypedDict, total=False):
    full_name: str
    age: int
    gender: str
    email: str
    mobile: str
    country: str
    profession: str
    current_step: str