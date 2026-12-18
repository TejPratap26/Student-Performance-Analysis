CREATE DATABASE IF NOT EXISTS student_performance;
USE student_performance;

CREATE TABLE IF NOT EXISTS students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(100) NOT NULL,
    class_name VARCHAR(30),
    gender VARCHAR(15),
    math DECIMAL(5,2),
    science DECIMAL(5,2),
    english DECIMAL(5,2),
    computer DECIMAL(5,2),
    social_science DECIMAL(5,2),
    attendance DECIMAL(5,2)
);
