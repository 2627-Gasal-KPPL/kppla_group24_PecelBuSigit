import json
from pathlib import Path

MENU_RELATIVE_PATH = Path("data") / "menu.json"

COMMANDS = [
    ("menu", "Menampilkan daftar menu"),
    ("add", "Menambahkan item ke keranjang"),
    ("cart", "Melihat isi keranjang"),
    ("update", "Mengubah jumlah item di keranjang"),
    ("remove", "Menghapus item dari keranjang"),
    ("clear", "Mengosongkan seluruh isi keranjang"),
    ("checkout", "Menyelesaikan pesanan"),
    ("exit", "Keluar dari aplikasi"),
]


def resolve_menu_path():
    # Memastikan agar progra dapat bekerja dari /src maupun root proyek 
    if MENU_RELATIVE_PATH.exists():
        return MENU_RELATIVE_PATH
    return Path(__file__).resolve().parent.parent / MENU_RELATIVE_PATH


def is_valid_menu_entry(entry):
    if not isinstance(entry, dict):
        return False
    has_required_keys = {"id", "name", "price"}.issubset(entry.keys())
    if not has_required_keys:
        return False
    valid_id = isinstance(entry["id"], int) and not isinstance(entry["id"], bool)
    valid_name = isinstance(entry["name"], str) and bool(entry["name"].strip())
    valid_price = (
        isinstance(entry["price"], (int, float))
        and not isinstance(entry["price"], bool)
        and entry["price"] >= 0
    )
    return valid_id and valid_name and valid_price


def load_menu():
    menu_path = resolve_menu_path()
    try:
        raw_content = menu_path.read_text(encoding="utf-8")
        parsed_data = json.loads(raw_content)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []

    if not isinstance(parsed_data, list):
        return []

    return [item for item in parsed_data if is_valid_menu_entry(item)]


def format_rupiah(amount):
    return f"Rp{int(amount):,}".replace(",", ".")


def parse_positive_int(raw_text):
    cleaned = raw_text.strip()
    if not cleaned.isdigit():
        return None
    value = int(cleaned)
    if value < 1:
        return None
    return value


def prompt_confirmation(prompt_text):
    answer = input(prompt_text).strip().lower()
    if answer == "y":
        return True
    if answer == "n":
        return False
    print("Input tidak valid, masukkan y atau n")
    return None


def find_menu_item_by_id(menu_items, menu_id):
    for item in menu_items:
        if item["id"] == menu_id:
            return item
    return None


def find_cart_item_by_menu_id(cart, menu_id):
    for item in cart:
        if item["menu_id"] == menu_id:
            return item
    return None


def calculate_cart_total(cart):
    return sum(item["price"] * item["qty"] for item in cart)


def show_menu(menu_items):
    if not menu_items:
        print("Data menu tidak tersedia")
        return

    print("\n=== DAFTAR MENU PECEL BU SIGIT ===")
    for item in menu_items:
        formatted_price = format_rupiah(item["price"])
        print(f"{item['id']}. {item['name']} - {formatted_price}")


def add_to_cart(menu_items, cart):
    if not menu_items:
        print("Data menu tidak tersedia")
        return

    raw_menu_id = input("Masukkan nomor menu: ")
    menu_id = parse_positive_int(raw_menu_id)
    selected_item = find_menu_item_by_id(menu_items, menu_id) if menu_id else None
    if selected_item is None:
        print("Nomor menu tidak valid")
        return

    raw_quantity = input("Masukkan jumlah: ")
    quantity = parse_positive_int(raw_quantity)
    if quantity is None:
        print("Jumlah harus berupa angka minimal 1")
        return

    existing_cart_item = find_cart_item_by_menu_id(cart, menu_id)
    if existing_cart_item is not None:
        existing_cart_item["qty"] += quantity
    else:
        cart.append(
            {
                "menu_id": selected_item["id"],
                "name": selected_item["name"],
                "price": selected_item["price"],
                "qty": quantity,
            }
        )

    print(f"{quantity}x {selected_item['name']} berhasil ditambahkan ke keranjang")


def view_cart(cart):
    if not cart:
        print("Keranjang masih kosong")
        return

    print("\n=== ISI KERANJANG ===")
    for index, item in enumerate(cart, start=1):
        subtotal = item["price"] * item["qty"]
        formatted_subtotal = format_rupiah(subtotal)
        print(f"{index}. {item['name']} ({item['qty']}x) - {formatted_subtotal}")

    total_price = calculate_cart_total(cart)
    print(f"Total: {format_rupiah(total_price)}")


def select_cart_item_index(cart):
    raw_item_number = input("Masukkan nomor item: ")
    item_number = parse_positive_int(raw_item_number)
    if item_number is None or item_number > len(cart):
        print("Item tidak ditemukan di keranjang")
        return None
    return item_number - 1


def update_cart(cart):
    if not cart:
        print("Keranjang masih kosong")
        return

    view_cart(cart)
    item_index = select_cart_item_index(cart)
    if item_index is None:
        return

    raw_new_quantity = input("Masukkan jumlah baru: ")
    new_quantity = parse_positive_int(raw_new_quantity)
    if new_quantity is None:
        print("Jumlah harus berupa angka minimal 1")
        return

    target_item = cart[item_index]
    target_item["qty"] = new_quantity
    print(f"Jumlah {target_item['name']} berhasil diperbarui menjadi {new_quantity}")


def remove_from_cart(cart):
    if not cart:
        print("Keranjang masih kosong")
        return

    view_cart(cart)
    item_index = select_cart_item_index(cart)
    if item_index is None:
        return

    target_item = cart[item_index]
    current_quantity = target_item["qty"]
    raw_remove_quantity = input("Masukkan jumlah yang ingin dihapus: ")
    remove_quantity = parse_positive_int(raw_remove_quantity)
    if remove_quantity is None or remove_quantity > current_quantity:
        print(f"Jumlah harus berupa angka antara 1 sampai {current_quantity}")
        return

    if remove_quantity == current_quantity:
        removed_item = cart.pop(item_index)
        print(f"{removed_item['name']} berhasil dihapus dari keranjang")
    else:
        target_item["qty"] -= remove_quantity
        print(
            f"{remove_quantity}x {target_item['name']} berhasil dihapus dari keranjang (sisa {target_item['qty']})"
        )


def clear_cart(cart):
    if not cart:
        print("Keranjang masih kosong")
        return

    confirmed = prompt_confirmation("Kosongkan keranjang? (y/n): ")
    if confirmed is True:
        cart.clear()
        print("Keranjang berhasil dikosongkan")
    elif confirmed is False:
        print("Pengosongan keranjang dibatalkan")


def checkout(cart):
    if not cart:
        print("Keranjang kosong, tidak dapat melakukan checkout")
        return

    view_cart(cart)
    confirmed = prompt_confirmation("Konfirmasi checkout? (y/n): ")
    if confirmed is True:
        cart.clear()
        print("Checkout berhasil, terima kasih telah memesan!")
    elif confirmed is False:
        print("Checkout dibatalkan")


def confirm_exit():
    confirmed = prompt_confirmation("Konfirmasi keluar? (y/n): ")
    if confirmed is True:
        print("Terima kasih telah memesan di Pecel Bu Sigit!")
        return True
    if confirmed is False:
        print("Batal keluar dari aplikasi")
    return False


def display_commands():
    print("\nPerintah tersedia:")
    for command_name, description in COMMANDS:
        print(f"  {command_name:<10} - {description}")


def execute_command(command, menu_items, cart):
    handlers = {
        "menu": lambda: show_menu(menu_items),
        "add": lambda: add_to_cart(menu_items, cart),
        "cart": lambda: view_cart(cart),
        "update": lambda: update_cart(cart),
        "remove": lambda: remove_from_cart(cart),
        "clear": lambda: clear_cart(cart),
        "checkout": lambda: checkout(cart),
    }

    if command == "exit":
        return confirm_exit()

    action = handlers.get(command)
    if action is None:
        print("Perintah tidak dikenali. Silakan pilih perintah yang tersedia.")
        return False

    action()
    return False


def main():
    menu_items = load_menu()
    cart = []

    print("Selamat datang di Aplikasi Pemesanan Pecel Bu Sigit")
    while True:
        display_commands()
        try:
            command = input("\n> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nAplikasi ditutup.")
            break

        should_exit = execute_command(command, menu_items, cart)
        if should_exit:
            break


if __name__ == "__main__":
    main()
