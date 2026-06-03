atm_vault_balance = 50000000
user_account_balance = 10000000


def menu():
    print("\n============= SMART ATM =============")
    print("1. Xem số dư")
    print("2. Nạp tiền")
    print("3. Rút tiền")
    print("4. Kết thúc giao dịch")
    print("=====================================")


def display_balances():
    """
    Hiển thị số dư tài khoản và tiền trong ATM.

    Returns:
        None
    """
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount):
    """
    Nạp tiền vào tài khoản.

    Parameters:
        amount (int): Số tiền nạp.

    Returns:
        bool: True nếu thành công.
    """
    global user_account_balance, atm_vault_balance

    user_account_balance += amount
    atm_vault_balance += amount

    return True


def check_withdrawal_rules(amount):
    """
    Kiểm tra điều kiện rút tiền.

    Parameters:
        amount (int): Số tiền cần rút.

    Returns:
        tuple: (status, fee, total_deduction)
    """
    fee = 1100
    total_deduction = amount + fee

    if amount % 50000 != 0:
        return "INVALID_AMOUNT", fee, total_deduction

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", fee, total_deduction

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", fee, total_deduction

    return "OK", fee, total_deduction


def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện rút tiền.

    Parameters:
        total_deduction (int): Tổng tiền bị trừ.
        amount_to_dispense (int): Số tiền khách nhận.

    Returns:
        None
    """
    global user_account_balance, atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    print("\nGiao dịch đang xử lý...")
    print("Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


def main():
    while True:
        menu()
        choice = input("Vui lòng chọn giao dịch (1-4): ")

        match choice:

            case "1":
                display_balances()

            case "2":
                print("\n--- NẠP TIỀN ---")

                try:
                    amount = int(input("Nhập số tiền muốn nạp: "))

                    if amount <= 0:
                        print("Số tiền không hợp lệ")
                        continue

                    if deposit_money(amount):
                        print(
                            f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND."
                        )

                except ValueError:
                    print("Vui lòng nhập số hợp lệ")

            case "3":
                print("\n--- RÚT TIỀN ---")

                try:
                    amount = int(input("Nhập số tiền cần rút: "))

                    if amount <= 0:
                        print("Số tiền không hợp lệ")
                        continue

                    status, fee, total_deduction = check_withdrawal_rules(amount)

                    if status == "INVALID_AMOUNT":
                        print("Số tiền rút phải là bội số của 50,000")

                    elif status == "INSUFFICIENT_FUNDS":
                        print("Giao dịch thất bại: Tài khoản không đủ tiền.")

                    elif status == "ATM_OUT_OF_CASH":
                        print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")

                    elif status == "OK":
                        execute_withdrawal(total_deduction, amount)

                except ValueError:
                    print("Vui lòng nhập số hợp lệ")

            case "4":
                print("Cảm ơn quý khách đã sử dụng dịch vụ!")
                break

            case _:
                print("Lựa chọn không hợp lệ")


main()