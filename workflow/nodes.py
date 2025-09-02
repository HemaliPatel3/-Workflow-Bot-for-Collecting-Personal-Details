from utils.llm import extract_value
from . import validators

def ask_name(state): return "What is your full name?"
def process_name(user_input, state):
    value = extract_value("Extract the full name.", user_input)
    valid = validators.validate_name(value)
    if valid: state["full_name"] = valid; return True
    return False

def ask_age(state): return "What is your age?"
def process_age(user_input, state):
    value = extract_value("Extract age as a number.", user_input)
    valid = validators.validate_age(value)
    if valid: state["age"] = valid; return True
    return False

def ask_gender(state): return "What is your gender? (Male/Female/Other)"
def process_gender(user_input, state):
    value = extract_value("Extract gender (Male/Female/Other).", user_input)
    valid = validators.validate_gender(value)
    if valid: state["gender"] = valid; return True
    return False

def ask_email(state): return "What is your email address?"
def process_email(user_input, state):
    value = extract_value("Extract only the email address.", user_input)
    valid = validators.validate_email(value)
    if valid: state["email"] = valid; return True
    return False

def ask_mobile(state): return "What is your mobile number?"
def process_mobile(user_input, state):
    value = extract_value("Extract only the phone number digits.", user_input)
    valid = validators.validate_mobile(value)
    if valid: state["mobile"] = valid; return True
    return False

def ask_country(state): return "Which country do you live in?"
def process_country(user_input, state):
    value = extract_value("Extract only the country name.", user_input)
    valid = validators.validate_country(value)
    if valid: state["country"] = valid; return True
    return False

def ask_profession(state): return "What is your profession?"
def process_profession(user_input, state):
    value = extract_value("Extract only the profession.", user_input)
    valid = validators.validate_profession(value)
    if valid: state["profession"] = valid; return True
    return False

def show_summary(state):
    return f"""

Name: {state.get('full_name')}
Age: {state.get('age')}
Gender: {state.get('gender')}
Email: {state.get('email')}
Mobile: {state.get('mobile')}
Country: {state.get('country')}
Profession: {state.get('profession')}
"""
