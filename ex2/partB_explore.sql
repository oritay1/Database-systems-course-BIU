-- =====================================================================
-- Helper for Part B - NOT part of the submission.
-- Before you start: run   python3 run_all.py   (database = state after A8)
-- Choose the "bar_ai" connection in SQLTools, select lines, press Cmd+E Cmd+E.
-- Part B only reads data (SELECT), so you can run things as many times as you like.
-- =====================================================================


-- ------------------------------ q1 ------------------------------
-- Who reports to whom

SELECT e1.emp_id, CONCAT(e1.first_name, ' ', e1.last_name) AS employee_name,
CASE
    WHEN department.name IS NULL THEN 'No Department'
    ELSE department.name
END AS department,

CASE
    WHEN e2.emp_id IS NULL THEN 'No Manager'
    ELSE CONCAT(e2.first_name, ' ', e2.last_name)
END AS manager_name

FROM employee AS e1
LEFT JOIN department ON e1.dept_id = department.dept_id
LEFT JOIN employee AS e2 ON e1.manager_id = e2.emp_id
ORDER BY e1.emp_id;


-- ------------------------------ q2 ------------------------------
SELECT model_name, model_type,
CASE
    WHEN api_usage.model_id IS NULL THEN 0
    ELSE  COUNT(api_usage.model_id)
END AS num_records,

CASE
    WHEN api_usage.model_id IS NULL THEN 0
    ELSE  SUM(tokens)
END AS total_tokens

FROM ai_model
LEFT JOIN api_usage ON ai_model.model_id = api_usage.model_id
GROUP BY ai_model.model_id, model_name, model_type

ORDER BY total_tokens DESC, model_name;






SELECT *
FROM ai_model;

SELECT *
FROM api_usage;


-- ------------------------------ q3 ------------------------------
SELECT
CASE
    WHEN monthly_salary < 15000 THEN 'Junior'
    WHEN monthly_salary >= 15000 AND monthly_salary <= 25000 THEN 'Mid'
    ELSE 'Senior'
END AS salary_level,
COUNT(emp_id) AS num_employees, 
AVG(monthly_salary) AS avg_salary

FROM employee

GROUP BY salary_level

ORDER BY avg_salary DESC;








SELECT *
FROM employee;


-- ------------------------------ q4 ------------------------------
WITH dept_avg AS (
    SELECT department.dept_id, department.name AS dept_name, AVG(employee.monthly_salary) AS avg_salary
    FROM employee, department
    WHERE employee.dept_id = department.dept_id
    GROUP BY department.dept_id, department.name
)

SELECT emp_id, first_name, last_name, dept_name AS department, monthly_salary, avg_salary AS dept_avg_salary , monthly_salary - avg_salary AS diff_from_avg

FROM employee, dept_avg

WHERE employee.dept_id = dept_avg.dept_id

ORDER BY department, monthly_salary DESC , emp_id;








SELECT *
FROM employee;

SELECT *
FROM department;

-- ------------------------------ q5 ------------------------------
WITH rank_tbl AS (
    SELECT emp_id, DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.monthly_salary DESC) AS salary_rank
    FROM employee AS e
)


SELECT department.name AS department, employee.emp_id,employee.first_name,employee.last_name, employee.monthly_salary, rank_tbl.salary_rank 

FROM employee, department, rank_tbl
WHERE employee.emp_id = rank_tbl.emp_id
AND employee.dept_id = department.dept_id
AND rank_tbl.salary_rank <= 2
ORDER BY department, salary_rank,employee.emp_id;


-- ------------------------------ q6 ------------------------------
SELECT customer.company_name, api_usage.usage_date, api_usage.tokens,
tokens - LAG(tokens, 1) OVER (PARTITION BY customer.company_name ORDER BY usage_date) AS tokens_change
FROM api_usage,customer
WHERE api_usage.customer_id = customer.customer_id
ORDER BY customer.company_name, usage_date;



SELECT *
FROM api_usage;

SELECT *
FROM customer;
-- ------------------------------ q7 ------------------------------

WITH helper_tbl AS(
    SELECT name AS department, SUM(project.budget) AS total_budget
    FROM project, department
    WHERE project.dept_id = department.dept_id
    GROUP BY project.dept_id, name
    ORDER BY name
)

SELECT department , total_budget
FROM helper_tbl
WHERE total_budget = (
    SELECT MAX(total_budget)
    FROM helper_tbl
)
ORDER BY department;
-- ------------------------------ q8 ------------------------------
-- version 1 with except (not allowed but works)
SELECT emp_id, first_name, last_name
FROM employee

EXCEPT

SELECT employee.emp_id, employee.first_name, employee.last_name
FROM project, assignment, employee
WHERE project.project_id = assignment.project_id
AND assignment.emp_id = employee.emp_id
AND end_date IS NULL

ORDER BY emp_id;

-- version 2 with not exists (allowed and works)

WITH helper_tbl AS (
    SELECT employee.emp_id
    FROM project, assignment, employee
    WHERE project.project_id = assignment.project_id
    AND assignment.emp_id = employee.emp_id
    AND end_date IS NULL
)


SELECT e.emp_id, e.first_name, e.last_name
FROM employee AS e
WHERE NOT EXISTS (
    SELECT *
    FROM helper_tbl
    WHERE helper_tbl.emp_id = e.emp_id
)
ORDER BY e.emp_id;








SELECT *
FROM employee;

SELECT *
FROM project;

SELECT *
FROM assignment;
-- ------------------------------ q9 ------------------------------

WITH helper_tbl AS (
    SELECT ai_model.model_name, model_type, usage_id, customer_id
    FROM ai_model,api_usage
    WHERE ai_model.model_id = api_usage.model_id
)

SELECT customer.customer_id, customer.company_name
FROM customer
WHERE EXISTS (
    SELECT *
    FROM helper_tbl
    WHERE customer.customer_id = helper_tbl.customer_id
    AND helper_tbl.model_type = 'LLM'
)
AND NOT EXISTS (
    SELECT *
    FROM helper_tbl
    WHERE customer.customer_id = helper_tbl.customer_id
    AND helper_tbl.model_type = 'Vision'
)
ORDER BY customer.customer_id;




SELECT *
FROM api_usage;


-- ------------------------------ q10 -----------------------------

WITH helper_tbl AS (
    SELECT customer_id, tokens, (tokens / 1000) * price_per_1k_tokens AS cost_per_usage
    FROM api_usage, ai_model
    WHERE api_usage.model_id = ai_model.model_id
),

helper_2_tbl AS (
    SELECT customer_id, SUM(cost_per_usage) AS total_cost
    FROM helper_tbl
    GROUP BY customer_id
)
SELECT company_name , tier, total_cost
FROM helper_2_tbl, customer
WHERE total_cost > (
    SELECT AVG(total_cost)
    FROM helper_2_tbl
    )
AND helper_2_tbl.customer_id = customer.customer_id
ORDER BY total_cost DESC

SELECT *
FROM customer


