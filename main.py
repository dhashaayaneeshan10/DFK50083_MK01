import logic

def main():
    while True:
        nama = input("Masukkan nama: ")
        nokp = input("Masukkan nombor kad pengenalan: ")

        sah, mesej = logic.sahkan_input(nama, nokp)

        if sah:
            break

        print("Ralat:", mesej)

    nama_format = logic.dapatkan_nama_berformat(nama, nokp)
    info_umur = logic.kira_umur(nokp)

    print()
    print(nama_format)
    print(info_umur)

if __name__ == "__main__":
    main()