create database CompanyDb;
use CompanyDB;
create table Employees(EmpID int primary key, EmpName varchar(500), salary int, JoinDate date); 
create table departments(DeptID int primary key, DeptName varchar(90));
alter table Employees add column (Email varchar(100));
alter table departments add column (dept_location varchar(101));
alter table employees drop EmpName;
alter table employees add column EmpName varchar(100);

alter table employees add foreign key(EmpID) references departments(deptid);

alter table employees drop foreign key EmpID;
alter table departments drop primary key;
alter table employees drop foreign key employees_ibfk_1;
alter table departments drop primary key;


alter table employees rename column EmpName to EmployeeName;

show create table employees;