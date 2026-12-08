# Student Information Management System

A web-based Student Information Management System developed using Python, Flask, MySQL, HTML5 and CSS3. It helps manage student records, courses, marks and academic results through a responsive dashboard.

## Features

- **Dashboard:** Student count, course count, marks statistics and average score.
- **Student Management:** Add, search and delete student records.
- **Course Management:** Add and delete courses.
- **Marks Management:** Enter and manage student marks.
- **Automatic Grading:** Calculate grades and pass/fail status.
- **Results Management:** Search academic results and export reports to CSV.
- **Responsive Interface:** Clean dark navy user interface.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| MySQL | Database management |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |

## Project Structure

```text
student-information-management-system/
│
├── README.md
├── venv/
│
└── student_ims/
    ├── app.py
    ├── schema.sql
    ├── requirements.txt
    ├── .env.example
    │
    ├── templates/
    │
    └── static/
        └── css/
            └── style.css
```

**Note:** The `venv` folder is created locally and should not be uploaded to GitHub. The `.env` file contains private database credentials and must not be uploaded.

## Requirements

- Python 3.10 or later
- MySQL Server or XAMPP MySQL
- MySQL Workbench (recommended)
- Visual Studio Code (recommended)

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Open the downloaded project folder in VS Code.

### 2. Create a Virtual Environment

Run these commands from the main repository folder:

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Navigate to the Application Folder

```bash
cd student_ims
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the MySQL Database

1. Open MySQL Workbench.
2. Connect to your MySQL Server.
3. Open `schema.sql`.
4. Execute the complete SQL script to create the database and required tables.

### 6. Configure Environment Variables

Create a file named `.env` inside the `student_ims` folder, beside `app.py`.

Copy the settings from `.env.example` and update your database credentials:

```dotenv
SECRET_KEY=change_this_secret_key
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=YOUR_MYSQL_PASSWORD
MYSQL_DB=student_ims
MYSQL_PORT=3306
```

Replace `YOUR_MYSQL_PASSWORD` with your actual MySQL password. Never commit this file to GitHub.

### 7. Run the Application

Make sure you are inside the `student_ims` folder and your virtual environment is activated.

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

## Troubleshooting

**MySQL Error 1045 – Access Denied**
- Verify your MySQL username and password.
- Check that the `.env` file is beside `app.py`.
- Ensure MySQL Server is running.
- Restart the Flask application after changing database settings.

**Module Not Found**
- Activate your virtual environment.
- Run `pip install -r requirements.txt`.

## Future Enhancements

- Student attendance management
- User authentication and role-based access
- PDF student report cards
- Academic performance charts
- Database backup and restore

## Security

This project is developed for educational purposes. Additional security measures, including authentication, role permissions, CSRF protection and audit logging, should be implemented before production deployment.

---

**Project Name:** Student Information Management System

**Backend:** Python + Flask

**Database:** MySQL

**Frontend:** HTML5 + CSS3
