class Instrument:
    def play(self):
        return "Wydaje dźwieńk."

class Stringed(Instrument):
    def play(self):
        return f"{super().play()} [Szarpnięcie struny]"

class Wind(Instrument):
    def play(self):
        return f"{super().play()} [Zadęcie w ustnik]"

class Guitar(Stringed):
    def play(self):
        return f"{super().play()} [Akord G-dur]"

class Trumpet(Wind):
    def play(self):
        return f"{super().play()} [Dźwięk trąbki]"

if __name__ == "__main__":
    instruments = [
        ("Instrument", Instrument()),
        ("Instrument strunowy", Stringed()),
        ("Gitara", Guitar()),
        ("Instrument dęty", Wind()),
        ("Trąbka", Trumpet()),
    ]

    for Label_pl, inst in instruments:
        print(f"{Label_pl}: {inst.play()}")