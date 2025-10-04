CREATE DATABASE payroll_db;

CREATE USER 'payroll_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON payroll_db.* TO 'payroll_user'@'localhost';
FLUSH PRIVILEGES;
