import logging
import os


logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    """Raised when transaction amount is invalid."""


class InsufficientBalanceError(Exception):
    """Raised when wallet balance is insufficient."""


class Wallet:
    """Simulated MoMo wallet."""

    def __init__(self):
        """Initialize wallet with zero balance."""
        self.balance = 0

    def deposit(self, amount):
        """Deposit money into wallet."""
        if amount <= 0:
            logging.error(
                "InvalidAmountError: Attempted to process %s VND.",
                amount
            )
            raise InvalidAmountError

        self.balance += amount

        logging.info(
            "Deposit successful: +%s VND. Current Balance: %s",
            amount,
            self.balance
        )

    def transfer(self, phone, amount):
        """Transfer money to another user."""
        if amount <= 0:
            logging.error(
                "InvalidAmountError: Attempted to process %s VND.",
                amount
            )
            raise InvalidAmountError

        if amount > self.balance:
            logging.error(
                "InsufficientBalanceError: Attempted to transfer "
                "%s VND with balance %s VND.",
                amount,
                self.balance
            )
            raise InsufficientBalanceError

        if amount >= 10000000:
            logging.warning(
                "High value transaction detected: %s VND to %s",
                amount,
                phone
            )

        self.balance -= amount

        logging.info(
            "Transfer successful: -%s VND to %s. "
            "Current Balance: %s",
            amount,
            phone,
            self.balance
        )

    def check_balance(self):
        """Return current balance."""
        logging.info(
            "Balance checked. Current Balance: %s",
            self.balance
        )
        return self.balance


def display_menu():
    """Display main menu."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("=====================================")


def deposit_money(wallet):
    """Handle deposit feature."""
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: "))
            wallet.deposit(amount)

            print(
                f"\nNạp tiền thành công: +{amount:,} VND"
            )
            print(
                f"Số dư hiện tại: "
                f"{wallet.balance:,} VND"
            )
            break

        except ValueError:
            logging.error(
                "ValueError: Invalid numeric input for deposit."
            )
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

        except InvalidAmountError:
            print(
                "Lỗi: Số tiền giao dịch "
                "phải lớn hơn 0."
            )


def transfer_money(wallet):
    """Handle transfer feature."""
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not (
        phone.isdigit() and
        len(phone) == 10
    ):
        print(
            "Lỗi: Số điện thoại phải gồm 10 số."
        )
        return

    try:
        amount = int(
            input(
                "Nhập số tiền cần chuyển: "
            )
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"số điện thoại {phone}."
        )
        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )
        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,} VND"
        )

    except ValueError:
        logging.error(
            "ValueError: Invalid numeric input "
            "for transfer."
        )
        print(
            "Lỗi: Vui lòng nhập số tiền hợp lệ."
        )

    except InvalidAmountError:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

    except InsufficientBalanceError:
        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )
        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )


def show_balance(wallet):
    """Display current balance."""
    print("\n--- SỐ DƯ VÍ MOMO ---")

    balance = wallet.check_balance()

    print(
        f"Số dư hiện tại: "
        f"{balance:,} VND"
    )


def main():
    """Main program."""
    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-4): "
        )

        if choice == "1":
            deposit_money(wallet)

        elif choice == "2":
            transfer_money(wallet)

        elif choice == "3":
            show_balance(wallet)

        elif choice == "4":
            logging.info("System shutdown")
            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ."
            )


if __name__ == "__main__":
    main()