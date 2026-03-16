from abc import ABC, abstractmethod

#ABC SOYUT SINIF OLUŞTURDUK, implementor ve abstraction kısımlarında lazım olacak

# 3) Implementor: TV ile nasıl konuşulacak? (Arayüz)
class TVDevice(ABC):
    @abstractmethod
    def power_on(self) -> None: ...
    @abstractmethod
    def power_off(self) -> None: ...
    @abstractmethod
    def set_channel(self, ch: int) -> None: ...
    @abstractmethod
    def set_volume(self, vol: int) -> None: ...


# 4) Concrete Implementors: Farklı TV markalarının gerçek davranışı
class SamsungTV(TVDevice):
    def __init__(self):
        self.on = False
        self.channel = 1
        self.volume = 10

    def power_on(self) -> None:
        self.on = True
        print("Samsung TV açıldı")

    def power_off(self) -> None:
        self.on = False
        print("Samsung TV kapandı")

    def set_channel(self, ch: int) -> None:
        self.channel = ch
        print(f"Samsung TV kanal {ch}")

    def set_volume(self, vol: int) -> None:
        self.volume = max(0, min(vol, 100))
        print(f"Samsung TV ses {self.volume}")


class LGTV(TVDevice):
    def __init__(self):
        self.on = False
        self.channel = 1
        self.volume = 10

    def power_on(self) -> None:
        self.on = True
        print("LG TV açıldı")

    def power_off(self) -> None:
        self.on = False
        print("LG TV kapandı")

    def set_channel(self, ch: int) -> None:
        self.channel = ch
        print(f"LG TV kanal {ch}")

    def set_volume(self, vol: int) -> None:
        self.volume = max(0, min(vol, 100))
        print(f"LG TV ses {self.volume}")


# 1) Abstraction: Kumandanın kullanıcıya sunduğu arayüz (markadan bağımsız)
class RemoteControl:
    def __init__(self, device: TVDevice):
        self.device = device  # <-- KÖPRÜ (bridge) noktası

    def set_device(self, device: TVDevice) -> None:
        """Runtime'da TV markasını değiştirebilirsin."""
        self.device = device

    def power_on(self):  self.device.power_on()
    def power_off(self): self.device.power_off()
    def channel(self, ch: int): self.device.set_channel(ch)
    def volume(self, vol: int):  self.device.set_volume(vol)



# 2) Refined Abstractions: Gelişmiş kumanda tipleri
class BasicRemote(RemoteControl):
    def next_channel(self):
        # Basit strateji: örnek olması için sabit +1
        self.channel( (getattr(self.device, "channel", 1) + 1) )

    def vol_up(self):
        self.volume( (getattr(self.device, "volume", 10) + 5) )



class AdvancedRemote(RemoteControl):
    def mute(self):
        self.volume(0)
        print("🔇 Sessize alındı")

    def quick_open_streaming(self):
        # TV markasından bağımsız “üst seviye” davranış
        print("🎬 Netflix açılıyor... (simülasyon)")





# --- Kullanım / Demo ---
if __name__ == "__main__":
    # Aynı kumanda, farklı TV'ler
    remote = BasicRemote(SamsungTV())
    remote.power_on()
    remote.channel(7)
    remote.vol_up()

    print("--- TV markası değişiyor (köprüyü koruyarak) ---")
    remote.set_device(LGTV())
    remote.next_channel()
    remote.power_off()

    print("--- Gelişmiş kumanda ile çalış ---")
    smart_remote = AdvancedRemote(LGTV())
    smart_remote.power_on()
    smart_remote.quick_open_streaming()
    smart_remote.mute()
    smart_remote.power_off()

