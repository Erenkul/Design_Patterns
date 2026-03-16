from abc import ABC, abstractmethod

# ICar arayüzü
class ICar(ABC):
    
    @abstractmethod
    def get_color(self):
        pass

    @abstractmethod
    def get_price(self):
        pass

    @abstractmethod
    def model_year(self):
        pass

    @abstractmethod
    def backup_camera(self):
        pass

    @abstractmethod
    def show_car_info(self):
        pass

# BMW sınıfı
class BMW(ICar):
    def __init__(self, color, price, model_year, backup_camera):
        self._color = color
        self._price = price
        self._model_year = model_year
        self._backup_camera = backup_camera

    def get_color(self):
        return self._color

    def get_price(self):
        return self._price

    def model_year(self):
        return self._model_year

    def backup_camera(self):
        return self._backup_camera

    def show_car_info(self):
        print("Araba Markası : BMW")
        print(f"Araba Fiyatı : {self._price}")
        print(f"Araba Model Yılı : {self._model_year}")
        print("Arka Kamera Özelliği : Var" if self._backup_camera else "Arka Kamera Özelliği : Yok")

# Audi sınıfı
class Audi(ICar):
    def __init__(self, color, price, model_year, backup_camera):
        self._color = color
        self._price = price
        self._model_year = model_year
        self._backup_camera = backup_camera

    def get_color(self):
        return self._color

    def get_price(self):
        return self._price

    def model_year(self):
        return self._model_year

    def backup_camera(self):
        return self._backup_camera

    def show_car_info(self):
        print("Araba Markası : Audi")
        print(f"Araba Fiyatı : {self._price}")
        print(f"Araba Model Yılı : {self._model_year}")
        print("Arka Kamera Özelliği : Var" if self._backup_camera else "Arka Kamera Özelliği : Yok")

# CarFactory sınıfı
class CarFactory:
    @staticmethod
    def create_car(mark, color, price, model_year, backup_camera):
        if mark == "BMW":
            return BMW(color, price, model_year, backup_camera)
        elif mark == "Audi":
            return Audi(color, price, model_year, backup_camera)
        else:
            raise ValueError(f"{mark} markasının üretimi desteklenmemektedir.")

# main benzeri kullanım
if __name__ == "__main__":
    bmw = CarFactory.create_car("BMW", "Siyah", 240000, 2016, True)
    audi = CarFactory.create_car("Audi", "Beyaz", 194000, 2018, False)

    bmw.show_car_info()
    print()
    audi.show_car_info()
