class UserRegistration:
    def __init__(self, email: str, password: str):
        if "@" not in email:
            raise ValueError("Niepoprawny adres e-mail: brak znaku '@'.")
        if len(password) < 8:
            raise ValueError("Hasło jest za krotkie: musi mieć co najmniej 8 znaków.")

        self.email = email
        self.password = password

if __name__ == "__main__":
    test_cases = [
        ("dmytro@example.com", "bezpieczne123"),
        ("dmytroexample.com", "bezpieczne123"),
        ("anna@example.com", "krotkie"),
    ]

    for email, password in test_cases:
        try:
            user = UserRegistration(email, password)
            print(f"Rejestracja zakończona sukcesem dla: {user.email}")
        except ValueError as err:
            print(f"Błąd rejestracji: {err}")