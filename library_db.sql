-- Library database setup, sample records, queries, and cleanup
CREATE DATABASE IF NOT EXISTS Library;
USE Library;

CREATE TABLE IF NOT EXISTS Members (
    member_id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    joined_on DATE NOT NULL
);

CREATE TABLE IF NOT EXISTS Books (
    book_id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(150) NOT NULL,
    category VARCHAR(60) NOT NULL,
    member_id INT NULL,
    CONSTRAINT fk_books_member
        FOREIGN KEY (member_id) REFERENCES Members(member_id)
        ON DELETE SET NULL
);

INSERT INTO Members (full_name, email, joined_on) VALUES
    ('Aarav Joshi', 'aarav.joshi@example.com', '2026-01-10'),
    ('Meera Kulkarni', 'meera.k@example.com', '2026-02-14'),
    ('Rohan Deshmukh', 'rohan.d@example.com', '2026-03-01'),
    ('Ananya Patwardhan', 'ananya.p@example.com', '2026-03-18'),
    ('Kabir Gokhale', 'kabir.g@example.com', '2026-04-05');

INSERT INTO Books (title, category, member_id) VALUES
    ('Database System Concepts', 'DBMS', 1),
    ('Clean Code', 'Software', 2),
    ('Designing Data-Intensive Applications', 'DBMS', 2),
    ('Introduction to Algorithms', 'DSA', 3),
    ('Graph Databases in Action', 'NoSQL', NULL),
    ('Fluent Python', 'Programming', 4);

SELECT category, COUNT(*) AS total_books
FROM Books
GROUP BY category
ORDER BY total_books DESC, category ASC;

SELECT member_id, full_name, email, INSTR(email, '@') AS at_position
FROM Members;
