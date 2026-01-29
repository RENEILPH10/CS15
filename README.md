1. Overall program design and class structure
The program is designed as a simple login authentication system using Object-Oriented Programming to keep the code organized and easy to understand.
It uses two main classes, User and Admin, which represent the two types of accounts in the system. Each class stores basic information such as username and password and contains a save() method that handles storing data in a file.
This structure was chosen because it reflects real-life roles and makes the program easier to manage and expand in the future.
By separating responsibilities into classes, the program follows the principle of encapsulation, keeping data and related functions together while making the main program logic cleaner and more readable.

3. User input handling and role of exception handling
User input is handled using the input() function, where users choose whether to log in, register, or exit, and then enter their role, username, and password.
The program uses conditional statements to guide users through the correct process based on their input.
Exception handling (try–except) plays an important role in preventing the program from crashing due to unexpected errors, such as missing files or invalid input.
For example, if the records file does not exist during login, the program catches the error and displays a helpful message instead of stopping abruptly.
This makes the program more stable and user-friendly, especially for first-time users.

5. Limitation and possible improvement
One major limitation of the current implementation is that passwords are stored in plain text inside the file, which is not secure and could easily be accessed by unauthorized users.
This can be improved by applying password hashing so that the actual password is never stored directly.
Another improvement would be to use inheritance by creating a parent Account class for both User and Admin, which would reduce code duplication and improve maintainability.
Adding better validation and more detailed error handling would also make the system more reliable and closer to real-world authentication systems.
