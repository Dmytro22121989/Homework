class Employee:
    def __init__(self, name, hourly_rate):
        self.name = name
        self.hourly_rate = hourly_rate

    def calculate_salary(self, hours):
        return self.hourly_rate * hours

class Programmer(Employee):
    def __init__(self, name, hourly_rate, programming_languages):
        super().__init__(name, hourly_rate)
        self.programming_languages = programming_languages

if __name__ == "__main__":
    dev = Programmer("Dmytro", 85.0, ["Python", "SQL", "Bash"])

    salary = dev.calculate_salary(160)
    print(f"Pracownik: {dev.name}")
    print(f"Języki: {', '.join(dev.programming_languages)}")
    print(f"Wynagrodzenie: {salary}")