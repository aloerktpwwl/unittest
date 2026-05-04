import re
from datetime import datetime

def validate_registration(first_name, last_name, email, dob, password, confirm_password):

    if not first_name or not last_name:
        return False

    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return False

    try:
        birth_date = datetime.strptime(dob, "%d/%m/%Y")
        if birth_date > datetime.now():
            return False
    except:
        return False

    if len(password) < 8:
        return False

    if password != confirm_password:
        return False

    return True
