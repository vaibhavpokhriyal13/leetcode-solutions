select(select DISTINCT salary from Employee ORDER By salary DESC LIMIT 1 OFFSET 1) AS SecondHighestSalary;
