# Student Information Management System

A Flask + MySQL web application for managing students, courses, marks and academic results.

## Features

- Dashboard with student, course, marks and average-score statistics
- Student register: add, search and delete students
- Course register: add and delete courses
- Marks entry with automatic grade and pass-status calculation
- Results report with search and CSV export
- Responsive dark navy user interface

## 1. Requirements

- Python 3.10+
- MySQL Server or XAMPP MySQL
- MySQL Workbench (recommended)
- Visual Studio Code (recommended)

## 2. Project Folder Structure

The project uses a virtual environment outside the application folder.

```text
student_ims_project/
│
├── venv/
│
└── student_ims/
    ├── app.py
    ├── .env
    ├── .env.example
    ├── schema.sql
    ├── requirements.txt
    ├── README.md
    │
    ├── templates/
    └── static/
        └── css/
            └── style.css
```

**Important:**
- `venv` is inside `student_ims_project`.
- `.env` is inside `student_ims`, beside `app.py`.
- Never upload `.env` to GitHub.

## 3. Create the MySQL Database

1. Open MySQL Workbench.
2. Connect to your MySQL Server.
3. Open the `schema.sql` file.
4. Execute the complete SQL script.

This creates the `student_ims` database and its required tables.

## 4. Configure Database Connection

Create a file named `.env` in the `student_ims` folder.

Add the following configuration:

```dotenv
SECRET_KEY=my_student_ims_secret

MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=YOUR_MYSQL_PASSWORD
MYSQL_DB=student_ims
MYSQL_PORT=3306
```

Replace `YOUR_MYSQL_PASSWORD` with your actual MySQL root password.

If your MySQL root account has no password, leave `MYSQL_PASSWORD` empty.

## 5. Install Dependencies

Open the VS Code terminal and navigate to the application folder:

```powershell
cd "C:\Users\Shree\Pictures\student_ims_project\student_ims"
```

Activate the virtual environment:

```powershell
..\venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## 6. Run the Application

Start the Flask application:

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## 7. Database Notes

- Sample data in `schema.sql` is optional starter data.
- Remove the INSERT statements if you want an empty database.
- The grade scale is defined in `grade_for()` inside `app.py`.
- Adjust the grade scale according to your college's official grading rules.

## 8. Security Notes

This is a student project starter. Before production use, consider adding:

- User authentication
- Role-based permissions
- CSRF protection
- Audit logs
- Stronger input validation
- Secure password handling

## 9. Troubleshooting

**MySQL Error 1045 – Access Denied**

- Check that `.env` exists beside `app.py`.
- Verify `MYSQL_USER` and `MYSQL_PASSWORD`.
- Confirm that MySQL Server is running.
- Restart Flask after changing `.env`.

**Module Not Found Error**

Activate the virtual environment and run:

```bash
pip install -r requirements.txt
```

---

**Project:** Student Information Management System  
**Technology:** Python, Flask, MySQL, HTML5 and CSS3  
**Development Environment:** Visual Studio Code