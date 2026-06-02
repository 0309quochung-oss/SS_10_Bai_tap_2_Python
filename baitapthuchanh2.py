playlist = []

while True:
    print("\n========== PLAYLIST MANAGEMENT ==========")
    print("1. Them bai hat")
    print("2. Xem danh sach phat")
    print("3. Xoa bai hat")
    print("4. Sap xep va trich xuat")
    print("5. Thoat")
    print("=========================================")

    choice = input("Nhap lua chon: ")

    if not choice.isdigit():
        print("Lua chon khong hop le, vui long nhap so nguyen")
        continue

    match choice:

        case "1":

            print("\n1. Them vao cuoi danh sach")
            print("2. Chen vao vi tri bat ky")

            sub_choice = input("Nhap lua chon: ")

            if not sub_choice.isdigit():
                print("Lua chon khong hop le, vui long nhap so nguyen")
                continue

            ten_bai_hat = input("Nhap ten bai hat: ")

            if sub_choice == "1":

                playlist.append(ten_bai_hat)

                print("Them thanh cong!")
                print("So bai hat hien tai:", len(playlist))

            elif sub_choice == "2":

                index = int(input("Nhap vi tri can chen: "))

                if index < 0 or index > len(playlist):
                    print("Vi tri khong hop le.")
                else:
                    playlist.insert(index, ten_bai_hat)

                    print("Them thanh cong!")
                    print("So bai hat hien tai:", len(playlist))

            else:
                print("Lua chon khong hop le")

        case "2":

            if len(playlist) == 0:
                print("Danh sach phat hien dang trong!")
                continue

            print("\n----- DANH SACH PHAT -----")

            for i in range(len(playlist)):
                print(f"{i + 1}. {playlist[i]}")

        case "3":

            if len(playlist) == 0:
                print("Danh sach phat hien dang trong!")
                continue

            print("\n1. Xoa theo ten")
            print("2. Xoa theo vi tri")

            sub_choice = input("Nhap lua chon: ")

            if not sub_choice.isdigit():
                print("Lua chon khong hop le, vui long nhap so nguyen")
                continue

            if sub_choice == "1":

                ten_bai_hat = input("Nhap ten bai hat can xoa: ")

                if ten_bai_hat in playlist:

                    playlist.remove(ten_bai_hat)

                    print(f"Da xoa bai hat '{ten_bai_hat}' khoi danh sach")

                else:
                    print("Khong tim thay bai hat trong danh sach phat.")

            elif sub_choice == "2":

                vi_tri = int(input("Nhap vi tri can xoa: "))

                if vi_tri <= 0 or vi_tri > len(playlist):
                    print("Vi tri khong hop le.")
                else:

                    bai_hat_da_xoa = playlist.pop(vi_tri - 1)

                    print(f"Da xoa bai hat '{bai_hat_da_xoa}' khoi danh sach")

            else:
                print("Lua chon khong hop le")

        case "4":

            if len(playlist) == 0:
                print("Danh sach phat hien dang trong!")
                continue

            print("\n1. Sap xep A-Z")
            print("2. Sap xep Z-A")
            print("3. Nghe thu 3 bai dau tien")

            sub_choice = input("Nhap lua chon: ")

            if not sub_choice.isdigit():
                print("Lua chon khong hop le, vui long nhap so nguyen")
                continue

            if sub_choice == "1":

                playlist.sort()

                for bai_hat in playlist:
                    print(bai_hat)

            elif sub_choice == "2":

                playlist.sort(reverse=True)

                for bai_hat in playlist:
                    print(bai_hat)

            elif sub_choice == "3":

                for bai_hat in playlist[:3]:
                    print(bai_hat)

            else:
                print("Lua chon khong hop le")

        case "5":

            print("Cam on ban da su dung dich vu. Tam biet!")
            break

        case _:

            print("Lua chon khong hop le, vui long nhap so nguyen")