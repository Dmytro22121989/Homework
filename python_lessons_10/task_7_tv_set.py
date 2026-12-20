class TV_set:
    def __init__(self, channel=1, volume=10, is_on=False):
        self.__channel = channel
        self.__volume = volume
        self.__is_on = is_on

    def turn_on(self):
        self.__is_on = True

    def turn_off(self):
        self.__is_on = False

    def change_channel(self, number):
        if not self.__is_on:
            print("Telewizor jest wyłączony. Nie mogę zmienić kanal.")
            return
        if number < 1:
            print("Numer kanalu powinien być co najmniej 1.")
            return
        self.__channel = number

    def volume_up(self, step=1):
        if not self.__is_on:
            print("Telewizor jest wyłączony. Nie mogę zmienić głosność.")
            return
        self.__volume = min(100, self.__volume + step)

    def volume_down(self, step=1):
        if not self.__is_on:
            print("Telewizor jest wyłączony. Nie mogę zmienić głosność.")
            return
        self.__volume = max(0, self.__volume - step)

    def info(self):
        status = "on" if self.__is_on else "off"
        print(f"Status: {status}, Kanal: {self.__channel}, Głosność: {self.__volume}")

if __name__ == "__main__":
    tv = TV_set()
    tv.info()

    tv.change_channel(5)
    tv.volume_up(10)
    tv.info()

    tv.turn_on()
    tv.change_channel(5)
    tv.volume_up(95)
    tv.info()

    tv.volume_up(20)
    tv.info()

    tv.volume_down(150)
    tv.info()

    tv.turn_off()
    tv.info()