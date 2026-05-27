username = ""
description = ""
hashtags = []

while True:
    print("1. Nhập dữ liệu")
    print("2. Chuẩn hóa tài khoản")
    print("3. Kiểm tra hashtag")
    print("4. Tìm kiếm và thay thế")
    print("5. Thoát")
    choice = input("Chọn chức năng: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    match choice:

        case "1":
            username = input("Nhập tài khoản: ").strip()
            if username == "":
                print("Tên tài khoản không được rỗng")
                continue
            title = input("Nhập tiêu đề: ").strip()
            description = input("Nhập mô tả: ").strip()
            if description == "":
                print("Mô tả video không được rỗng")
                continue
            hashtag_input = input(
                "Nhập hashtag: "
            )
            hashtags = hashtag_input.split(",")

            print("===== BÁO CÁO =====")
            print("Tài khoản:", username)
            print(
                "Tiêu đề:",
                title.title()
            )

            print(
                "Độ dài mô tả:",
                len(description)
            )
            print(
                "Số từ:",
                len(description.split())
            )

            print(
                "Số hashtag:",
                len(hashtags)
            )

            print(
                "Mô tả thường:",
                description.lower()
            )

            print(
                "Mô tả hoa:",
                description.upper()
            )

        case "2":
            account = input(
                "Nhập tài khoản: "
            ).strip()
            if account == "":
                print("Tên tài khoản không được rỗng")
            else:
                print(
                    "Tài khoản chuẩn hóa:",
                    "@" + account.lower()
                )

        case "3":

            tag = input(
                "Nhập hashtag: "
            ).strip()
            if tag == "":
                print("Hashtag không được rỗng")
            elif not tag.startswith("#"):
                print(
                    "Hashtag phải bắt đầu bằng #"
                )
            elif " " in tag:
                print(
                    "Hashtag không được có khoảng trắng"
                )
            else:
                print("Hashtag hợp lệ")

                hashtags.append(tag)

        case "4":

            if description == "":
                print("Chưa có mô tả")
                continue
            old = input(
                "Từ khóa cần tìm: "
            )
            new = input(
                "Từ khóa thay thế: "
            )
            if old in description:
                print(
                    "Số lần xuất hiện:",
                    description.count(old)
                )

                print(
                    "Mô tả mới:"
                )

                print(
                    description.replace(old, new)
                )

            else:
                print(
                    "Không tìm thấy từ khóa"
                )

        case "5":

            print("Thoát chương trình")

            break

        case _:

            print("Chọn từ 1 đến 5")