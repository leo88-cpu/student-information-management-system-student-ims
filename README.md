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

The virtual environment is created outside the application folder.

```text
student_ims_project/
│
├── venv/                    # Local virtual environment (not uploaded)
│
└── student_ims/
    ├── app.py
    ├── .env                 # Local database configuration (not uploaded)
    ├── .env.example
    ├── schema.sql
    ├── requirements.txt
    ├── README.md
    │
    ├── templates/
    │
    └── static/
        └── css/
            └── style.css
```

**Important:**
- `venv` is created inside the main `student_ims_project` folder.
- `.env` must be inside `student_ims`, beside `app.py`.
- Never upload `.env` or `venv` to GitHub.
- Use `.env.example` as a template for your local configuration.

## 3. Clone the Repository

Clone the repository using Git:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```powershell
cd student-information-management-system
```

> Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL. If your repository has a different name, use that folder name in the `cd` command.

## 4. Create and Activate Virtual Environment

Create the virtual environment in the main project folder:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again:

```powershell
.\venv\Scripts\Activate.ps1
```

## 5. Install Dependencies

Navigate to the application folder:

```powershell
cd student_ims
```

Install the required packages:

```powershell
pip install -r requirements.txt
```

## 6. Create the MySQL Database

1. Open MySQL Workbench.
2. Connect to your MySQL Server.
3. Open the `schema.sql` file from the `student_ims` folder.
4. Execute the complete SQL script.

This creates the `student_ims` database and its required tables.

## 7. Configure Database Connection

Create a file named `.env` inside the `student_ims` folder, beside `app.py`.

Add the following configuration:

```dotenv
SECRET_KEY=my_student_ims_secret

MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=YOUR_MYSQL_PASSWORD
MYSQL_DB=student_ims
MYSQL_PORT=3306
```

Replace `YOUR_MYSQL_PASSWORD` with your actual MySQL password.

If your MySQL root account has no password, use:

```dotenv
MYSQL_PASSWORD=
```

**Security:** Never commit your actual `.env` file or database password to GitHub.

## 8. Run the Application

Make sure your virtual environment is activated and your terminal is inside the `student_ims` folder.

Start the Flask application:

```powershell
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 9. Database Notes

- Sample data in `schema.sql` is optional starter data.
- Remove the `INSERT` statements if you want an empty database.
- The grade scale is defined in `grade_for()` inside `app.py`.
- Adjust the grade scale according to your college's official grading rules.

## 10. Security Notes

This is an academic student project. Before production use, consider adding:

- User authentication
- Role-based permissions
- CSRF protection
- Audit logs
- Stronger input validation
- Secure password handling

## 11. Troubleshooting

### MySQL Error 1045 – Access Denied

- Check that `.env` exists beside `app.py`.
- Verify `MYSQL_USER` and `MYSQL_PASSWORD`.
- Confirm that MySQL Server is running.
- Check the MySQL port.
- Restart Flask after changing `.env`.

### Module Not Found Error

Make sure the virtual environment is activated, then run:

```powershell
pip install -r requirements.txt
```

### PowerShell Activation Error

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the virtual environment again.

---

**Project:** Student Information Management System  
**Technology:** Python, Flask, MySQL, HTML5 and CSS3  
**Development Environment:** Visual Studio Code
