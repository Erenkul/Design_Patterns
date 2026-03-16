import copy

class Weapon:
    def __init__(self, type, damage):
        self.type = type
        self.damage = damage

    def __str__(self):
        return f"Weapon(type={self.type}, damage={self.damage})"


class Soldier:
    def __init__(self, name, health, weapon):
        self.name = name
        self.health = health
        self.weapon = weapon  # İç nesne (Weapon)

    def __str__(self):
        return (f"Soldier(name={self.name}, health={self.health}, "
                f"weapon={self.weapon})")

    def clone_shallow(self):
        """Shallow Copy"""
        return copy.copy(self)

    def clone_deep(self):
        """Deep Copy"""
        return copy.deepcopy(self)


if __name__ == "__main__":
    # Orijinal nesne
    weapon1 = Weapon("Sword", 50)
    soldier1 = Soldier("John", 100, weapon1)

    print("=== ORİJİNAL NESNE ===")
    print(soldier1)
    print(f"Soldier1 hash     : {hex(id(soldier1))}")
    print(f"Weapon1  hash     : {hex(id(soldier1.weapon))}")

    # Shallow Copy
    soldier2 = soldier1.clone_shallow()
    print("\n=== SHALLOW COPY ===")
    print(soldier2)
    print(f"Soldier2 hash     : {hex(id(soldier2))}")
    print(f"Weapon2  hash     : {hex(id(soldier2.weapon))} (aynı referans)")

    # Deep Copy
    soldier3 = soldier1.clone_deep()
    print("\n=== DEEP COPY ===")
    print(soldier3)
    print(f"Soldier3 hash     : {hex(id(soldier3))}")
    print(f"Weapon3  hash     : {hex(id(soldier3.weapon))} (farklı referans)")

    # Değişiklikleri test et
    print("\n--- SHALLOW ve DEEP Copy Farkı ---")
    soldier1.weapon.type = "Gun"
    soldier1.weapon.damage = 80

    print("ORİJİNAL  :", soldier1)
    print("SHALLOW   :", soldier2)  # Silah değişir (aynı referans)
    print("DEEP      :", soldier3)  # Silah değişmez (farklı kopya)



# ÜST NESNE HASH KONTROLÜ
    print("\nHash Kontrolü (Soldier):")
    print(f"ORIGINAL Soldier hash: {hex(id(soldier1))}")
    print(f"SHALLOW  Soldier hash: {hex(id(soldier2))}")
    print(f"DEEP     Soldier hash: {hex(id(soldier3))}")



    print("\nHash Kontrolü (Weapon):")
    print(f"ORIGINAL Weapon hash: {hex(id(soldier1.weapon))}")
    print(f"SHALLOW  Weapon hash: {hex(id(soldier2.weapon))}")
    print(f"DEEP     Weapon hash: {hex(id(soldier3.weapon))}")


#a = [1, 2, 3]
#b = copy.copy(a)
#print(id(a))  # 0x7fb0a0e2c580
#print(id(b))  # 0x7fb0a0e2c6c0  (farklı adres) ama içerik aynı
