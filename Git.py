# -- CREATE TABLE student (
# --     id INT,
# --     name VARCHAR(50),
# --     age INT,
# --     marks INT,
# --     city VARCHAR(50)
# -- );

# -- INSERT INTO student VALUES
# -- (1, "Rahul", 20, 85, "Bangalore"),
# -- (2, "Shreyas", 25, 89, "Mumbai"),
# -- (3, "Ganesh", 21, 99, "Kolkata"),
# -- (4, "Anjali", 19, NULL, "Mysore"),
# -- (5, "Ravi", 22, 70, "Bangalore"),
# -- (6, "Sneha", 23, 60, "Delhi"),
# -- (7, "Kiran", 20, 75, "Mumbai"),
# -- (8, "Pooja", 21, 82, "Bangalore"),
# -- (9, "Amit", 24, 91, "Delhi"),
# -- (10, "Neha", 22, 68, "Mysore");


# -- select marks from student
# -- order by marks desc
# -- limit 3

# -- select marks from student
# -- where marks>90 or marks<70

# -- select * from student
# -- where city != "Bangalore" and marks>70

# -- select city, count(*) from student
# -- group by city;

# -- select city, avg(marks) from student
# -- group by city;

# -- select city, max(marks) from student
# -- group by city;

# -- select city from student
# -- where marks >75
# -- group by city;
# -- select min(marks)
# -- from student

# -- select marks from student
# -- order by marks desc;

# -- select name, age 
# -- from student
# -- where age = (select min(age) from student);

# -- select * from student
# -- where city not in ("Bangalore","mumbai");

# -- select * from student
# -- where city not in ("delhi");

# -- select * from student
# -- where marks> 80 and city = "bangalore" 

# -- select count(*) from student
# -- select * from student
# -- where marks>1

# -- select avg(marks) from student

# -- select min(marks) from student