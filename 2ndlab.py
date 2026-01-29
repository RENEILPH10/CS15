# Login Authentication System

class User:
    def __init__(self, name, password):
        self.name = name
        self.password = password

    def save(self):
        try:
            with open("Records.txt", "a") as f:
                f.write(f"User: {self.name}, {self.password}\n")
            print("User registered successfully!")
        except Exception as e:
            print("Error saving user:", e)


class Admin:
    def __init__(self, name, password):
        self.name = name
        self.password = password

    def save(self):
        try:
            with open("Records.txt", "a") as f:
                f.write(f"Admin: {self.name}, {self.password}\n")
            print("Admin registered successfully!")
        except Exception as e:
            print("Error saving admin:", e)


def main():
    print("=== Welcome to Login Authentication System ===")

    while True:
        print("\n[1] Login\n[2] Register\n[3] Exit")
        choice = input("Select option: ")


        if choice == "1":
            try:
                print("\nLOGIN SECTION")
                role = input("Enter role (user/admin): ").lower()

                name = input("Enter Username: ")
                password = input("Enter Password: ")

                found = False
                with open("Records.txt", "r") as f:
                    for line in f:
                        if role.capitalize() in line and name in line and password in line:
                            found = True
                            break

                if found:
                    print("Login successful!")
                else:
                    print("Invalid credentials!")

            except FileNotFoundError:
                print("No records found. Please register first.")


        elif choice == "2":
            try:
                print("\nREGISTER SECTION")
                role = input("Enter role (user/admin): ").lower()

                name = input("Enter Username: ")
                password = input("Enter Password: ")

                if role == "user":
                    user = User(name, password)
                    user.save()

                elif role == "admin":
                    admin = Admin(name, password)
                    admin.save()

                else:
                    print("Invalid role.")

            except Exception as e:
                print("Unexpected error:", e)


        elif choice == "3":
            print("Exiting system...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
