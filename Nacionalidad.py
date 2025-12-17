class Nacionalidad:
    def __init__(self, cuenta, nationality):
        self.nation = nationality
        self.cuenta = cuenta

    def show(self):
        print(f"{self.cuenta}. {self.nation}")
      