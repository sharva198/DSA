create database TCL;
use tcl;
create table orders (
	order_id int primary key,
    customer_name varchar(100),
    status varchar(50)
    );
    
desc orders;
set autocommit=0;

begin;

insert into orders values (101, 'geet', 'pending');
insert into orders values (102, 'bob', 'pending');
select * from orders;
truncate table orders;
rollback;
commit;

-- for commit
insert into orders values (101, 'alice', 'pending');
insert into orders values (102, 'bob', 'pending');
select * from orders;
commit;

insert into orders values (103, 'john', 'pending');
insert into orders values (104, 'hal', 'pending');
rollback;
commit;
update orders set customer_name='raj' where order_id=102;
rollback;

-- step 1 insert a few orders
insert into orders values (105, 'om', 'pending');
insert into orders values (106, 'sahil', 'pending');
savepoint sp1;
select * from orders;






