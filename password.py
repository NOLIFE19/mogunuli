class User:
    def __init__(self, name, lastname, age, username, password):
        self.name = name
        self.lastname = lastname
        self.age = age
        self.username = username
        self.password = password

    def password_validator(self):
        password = self.password

        if len(password) < 8:
            return "Password must be at least 8 characters long."

        if not any(char.isupper() for char in password):
            return "Password must contain at least one uppercase letter."

        if not any(char.islower() for char in password):
            return "Password must contain at least one lowercase letter."

        if not any(char.isdigit() for char in password):
            return "Password must contain at least one digit."

        if not any(char in "!@#$%^&*()" for char in password):
            return "Password must contain at least one special character."

        for char in password:
            if password.count(char) > 2:
                return "A character cannot appear more than twice."
    
            normalized_password = password.casefold()

        personal_data = (
            self.name.casefold(),
            self.lastname.casefold(),
            str(self.age),
        )

        for value in personal_data:
            if value and value in normalized_password:
                return "Password cannot contain your name, lastname, or age."

        return "Password is valid."