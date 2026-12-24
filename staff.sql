create database Institute;
show databases;

use Institute;

create table staff (staff_id int, first_name varchar(55), last_name varchar(44), DOB date, dept_id int);

create table department (dept_id int, dept_name varchar(44), dept_location varchar(44));

desc staff;
desc department;

alter table staff add column location varchar(55), add column joining_year year;
alter table staff add column age int, add column contact_no varchar(10); 
alter table staff modify column joining_year INT;
alter table staff modify column last_name text;
alter table staff drop contact_no;
select * from staff;

alter table staff add primary key(staff_id);
alter table department add primary key(dept_id);

alter table staff add foreign key(dept_id) references department (dept_id);

alter table staff rename staff1; desc staff1;
rename table staff1 to staff;

alter table staff rename column  first_name to FirstName;

drop table department;
drop table staff;

drop database institute;



