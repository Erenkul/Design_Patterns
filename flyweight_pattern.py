import random

# ---- 1. Temel Asker Arayüzü ----
class Soldier:
    def calculate_damage(self):
        raise NotImplementedError

    def assign_random_values(self):
        raise NotImplementedError

# ---- 2. Süvari (Cavalry) ----
class Cavalry(Soldier):
    object_counter = 0  # Kaç tane Cavalry nesnesi üretildi?

    def __init__(self):
        self.name = "Süvari"
        self.weapon = "Kılıç"
        self.health = 0
        self.agility = 0
        self.power = 0
        Cavalry.object_counter += 1  # Her oluşturulduğunda sayacı artır

    def assign_random_values(self):
        self.health = random.randint(80, 179)
        self.agility = random.randint(85, 184)
        self.power = random.randint(90, 189)

    def calculate_damage(self):
        return ((self.health * 1) + (self.agility * 2) + (self.power * 3)) / 11.0

# ---- 3. Okçu (Archer) ----
class Archer(Soldier):
    object_counter = 0  # Kaç tane Archer nesnesi üretildi?

    def __init__(self):
        self.name = "Okçu"
        self.weapon = "Ok"
        self.health = 0
        self.agility = 0
        self.power = 0
        Archer.object_counter += 1

    def assign_random_values(self):
        self.health = random.randint(80, 179)
        self.agility = random.randint(90, 189)
        self.power = random.randint(85, 184)

    def calculate_damage(self):
        return ((self.health * 2) + (self.agility * 3) + (self.power * 2)) / 12.0

# ---- 4. Flyweight Factory ----
class SoldierFactory:
    _soldiers = {}  # Asker türlerini cache’te saklayacak

    @staticmethod
    def create_soldier(soldier_type):
        # Eğer bu tipten asker yoksa oluştur
        if soldier_type not in SoldierFactory._soldiers:
            if soldier_type == "Süvari":
                SoldierFactory._soldiers[soldier_type] = Cavalry()
            elif soldier_type == "Okçu":
                SoldierFactory._soldiers[soldier_type] = Archer()
        # Varsa aynı nesneyi döndür
        return SoldierFactory._soldiers[soldier_type]

# ---- 5. SoldierProvider (kullanıcıya asker sağlıyor) ----
class SoldierProvider:
    @staticmethod
    def provide_soldier(num_cavalry, num_archer):
        for _ in range(num_cavalry):
            soldier = SoldierFactory.create_soldier("Süvari")
            soldier.assign_random_values()
            print(f"Temin edilen Süvari'nin hasarı: {soldier.calculate_damage():.0f}")

        for _ in range(num_archer):
            soldier = SoldierFactory.create_soldier("Okçu")
            soldier.assign_random_values()
            print(f"Temin edilen Okçu'nun hasarı: {soldier.calculate_damage():.0f}")

# ---- 6. Main (çalıştırma kısmı) ----
if __name__ == "__main__":
    SoldierProvider.provide_soldier(3, 2)
    print("--")
    print(f"Toplam Süvari nesnesi: {Cavalry.object_counter}")
    print(f"Toplam Okçu nesnesi  : {Archer.object_counter}")
