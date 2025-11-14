I see you've uploaded the Python code again, asking for a README. This is the same code you provided previously.

Here is the README file based on the structure and functionality of your script, which I've saved as `BOOK_3.PY` (matching your uploaded file name).

## 📄 README.md for `BOOK_3.PY`

# Simple Console Library Application

This script, `BOOK_3.PY`, is a simple, interactive Python program designed to demonstrate basic console input/output, function calls, and conditional logic. It simulates a tiny library system where a user can choose to continue or exit, and then select a book to view its description.

## 🚀 Getting Started

### Prerequisites

  * Python 3.x installed on your system.

### Running the Application

1.  **Save the Code:** Ensure the provided Python code is saved in a file named `BOOK_3.PY`.

2.  **Execute:** Open your terminal or command prompt, navigate to the directory where the file is located, and run the script:

    ```bash
    python BOOK_3.PY
    ```

## ✨ Features

The application runs through two interactive phases:

### 1\. Initial Menu (`run()` function)

The user is first prompted to continue or exit the program.

  * **Press 1:** Continues to the book selection.
  * **Press 2:** Prints a farewell message and immediately terminates the program (`exit()`).

### 2\. Book Selection

The user is asked which book they want to access. **Note**: Although the script internally displays the books as English, Java, and Python, it checks the user's input against the numerical strings **"3"**, **"4"**, and **"5"**.

| Input | Book Accessed | Description Printed |
| :---: | :---: | :--- |
| **3** | English | "English is a global language..." |
| **4** | Java/JavaScript | "JavaScript is a high-level..." |
| **5** | Python | "Python is a versatile, high-level..." |
| **Other** | N/A | Prints no book information. |

### 3\. Final Menu

After the book selection process, the `run()` function is called a second time, prompting the user again to continue or exit.

## ⚠️ Notes on Code Logic

The logic for book selection in the current script is **unusual** and should be noted if the script is to be maintained or modified:

  * The program asks "Which book do you want to access : " but provides **no menu list** of the numerical options (3, 4, 5).
  * The variable `book_no = ["english","java","python"]` is defined but **never used** in the selection logic.
  * The checks for input "3" are **repeated** using separate `if` statements before the `elif` block begins.
