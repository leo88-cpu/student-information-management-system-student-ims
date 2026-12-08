CREATE DATABASE IF NOT EXISTS student_ims CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE student_ims;

CREATE TABLE IF NOT EXISTS students (
  student_id INT AUTO_INCREMENT PRIMARY KEY,
  roll_no VARCHAR(30) NOT NULL UNIQUE,
  full_name VARCHAR(120) NOT NULL,
  email VARCHAR(150) UNIQUE,
  phone VARCHAR(25),
  department VARCHAR(80),
  study_year VARCHAR(30),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS courses (
  course_id INT AUTO_INCREMENT PRIMARY KEY,
  course_code VARCHAR(20) NOT NULL UNIQUE,
  course_name VARCHAR(120) NOT NULL,
  credits TINYINT UNSIGNED DEFAULT 3,
  semester VARCHAR(30)
);

CREATE TABLE IF NOT EXISTS marks (
  mark_id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  course_id INT NOT NULL,
  assessment VARCHAR(80) NOT NULL,
  score DECIMAL(5,2) NOT NULL,
  max_score DECIMAL(5,2) NOT NULL DEFAULT 100,
  exam_date DATE,
  CONSTRAINT fk_marks_student FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
  CONSTRAINT fk_marks_course FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE,
  CONSTRAINT uq_student_course_assessment UNIQUE (student_id, course_id, assessment),
  CONSTRAINT chk_score CHECK (score >= 0 AND score <= max_score),
  INDEX idx_marks_student (student_id),
  INDEX idx_marks_course (course_id)
);

INSERT IGNORE INTO courses (course_code,course_name,credits,semester) VALUES
('CS301','Database Management Systems',4,'Semester V'),
('CS302','Web Technology',3,'Semester V'),
('CS303','Python Programming',3,'Semester V');

INSERT IGNORE INTO students (roll_no,full_name,email,phone,department,study_year) VALUES
('CS2026001','Aarav Sharma','aarav@example.com','9876543210','Computer Science','TY B.Sc.'),
('CS2026002','Isha Patel','isha@example.com','9876543211','Computer Science','TY B.Sc.'),
('CS2026003','Kabir Joshi','kabir@example.com','9876543212','Computer Science','TY B.Sc.');

INSERT IGNORE INTO marks (student_id,course_id,assessment,score,max_score,exam_date) VALUES
(1,1,'Internal Assessment',86,100,'2026-11-20'),
(1,2,'Internal Assessment',78,100,'2026-11-21'),
(2,1,'Internal Assessment',92,100,'2026-11-20'),
(2,3,'Internal Assessment',67,100,'2026-11-22'),
(3,2,'Internal Assessment',54,100,'2026-11-21');
