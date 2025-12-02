from collections import deque

# Inisialisasi stack menggunakan deque
stack = deque()

def tampilkan_stack():
    print("Isi Stack Saat Ini:", list(stack))
    print("-" * 40)

while True:
    print("\n=== PROGRAM STACK ===")
    print("1. Append (tambah kanan)")
    print("2. AppendLeft (tambah kiri)")
    print("3. Pop (hapus kanan)")
    print("4. PopLeft (hapus kiri)")
    print("5. Clear (hapus semua)")
    print("6. Keluar")
    
    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        data = input("Masukkan data yang ingin ditambahkan: ")
        stack.append(data)
        print(f"'{data}' telah ditambahkan ke stack (kanan).")
        tampilkan_stack()

    elif pilihan == "2":
        data = input("Masukkan data yang ingin ditambahkan di kiri: ")
        stack.appendleft(data)
        print(f"'{data}' telah ditambahkan ke stack (kiri).")
        tampilkan_stack()

    elif pilihan == "3":
        if stack:
            data = stack.pop()
            print(f"Data '{data}' dihapus dari stack (kanan).")
        else:
            print("Stack kosong, tidak dapat melakukan pop.")
        tampilkan_stack()

    elif pilihan == "4":
        if stack:
            data = stack.popleft()
            print(f"Data '{data}' dihapus dari stack (kiri).")
        else:
            print("Stack kosong, tidak dapat melakukan popleft.")
        tampilkan_stack()

    elif pilihan == "5":
        stack.clear()
        print("Seluruh data dalam stack telah dihapus.")
        tampilkan_stack()

    elif pilihan == "6":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid. Silakan pilih antara 1-6.")
