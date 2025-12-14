class Coffee:

    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:

    def __init__(self):
        self.items = []

    def add_items(self, coffee):
        self.items.append(coffee)
        print(f"\nMenambahkan {coffee.name} ke pesanan Anda")

    def total(self):
        return sum(item.price for item in self.items)

    def show_order(self):
        if not self.items:
            print("Tidak ada pesanan")
            
        print("\nPesanan Anda:")
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item.name} - Rp{item.price}")
        print(f"Total: Rp{self.total()}\n")

    def checkout(self):
        if not self.items:
            print("Pesanan Anda kosong")
            return
        
        self.show_order()

        confirm = input("Lanjut checkout? (ya/tidak): ").strip().lower()
        if confirm == 'ya':
            print("Selamat menikmati pesanan Anda. Terima kasih")
            self.items.clear()

        else:
            print("Batal checkout")

def main():
        menu = [
            Coffee("Kopi Hitam", 2500),
            Coffee("Kopi Putih", 3500),
            Coffee("Kopi Hitam + Susu", 4000),
            Coffee("Americano", 10000)
        ]

        order = Order()

        while True:
            print("\n--- Menu Kopi ---")
            for i, coffee in enumerate(menu, 1):
                print(f"{i}. {coffee.name} - Rp{coffee.price}")
            
            print("5. Lihat pesanan")
            print("6. Checkout")
            print("7. Keluar")

            choice = input("\nPilih salah satu:")
            print("------------------")
            if choice in ['1', '2', '3', '4']:
                order.add_items(menu[int(choice) - 1])
            
            elif choice == '5':
                order.show_order()

            elif choice == '6':
                order.checkout()

            elif choice == '7':
                print("\nTerima kasih sudah mampir")
                break

            else:
                print("\nPilihan tidak valid. Mohon memilih lagi")

if __name__ == "__main__":
    main()