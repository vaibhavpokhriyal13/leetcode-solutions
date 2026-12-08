select(
    select DISTINCT salary from Employee ORDER by salary DESC LIMIT 1 OFFSET 1
) AS SecondHighestSalary;
