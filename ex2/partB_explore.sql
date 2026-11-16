-- =====================================================================
-- Helper for Part B - NOT part of the submission.
-- Before you start: run   python3 run_all.py   (database = state after A8)
-- Choose the "bar_ai" connection in SQLTools, select lines, press Cmd+E Cmd+E.
-- Part B only reads data (SELECT), so you can run things as many times as you like.
-- =====================================================================


-- ------------------------------ q1 ------------------------------
-- Who reports to whom
-- columns: emp_id, employee_name, department, manager_name   | sort: emp_id

-- look at the data:
SELECT emp_id, employee_name, last_name, department

CASE
    WHEN dept.id = NULL THEN 'No Department'
    ELSE dept_id
END AS dept_id
    
CASE
    WHEN manager_id = NULL THEN 'No Manager'
    ELSE --some kind of sub query to find the full name of the manager by his id
END AS manager_name
FROM employee
CONCAT(first_name, ' ', last_name) AS employee_name
ORDER BY emp_id;

-- build your query here, step by step:
SELECT e1.emp_id, CONCAT(e1.first_name, ' ', e1.last_name) AS employee_name
CASE
    WHEN department.name IS NULL THEN 'No Department'
    ELSE department.name
END AS department,

CASE
    WHEN manager_name IS NULL THEN 'No Manager'
    ELSE CONCAT(e2.first_name, ' ', e2.last_name)
END AS manager_name

FROM employee AS e1
LEFT JOIN department ON e1.dept_id = department.dept_id
LEFT JOIN employee AS e2 ON e1.manager_id = e2.emp_id
ORDER BY e1.emp_id;


-- ------------------------------ q2 ------------------------------



-- ------------------------------ q3 ------------------------------



-- ------------------------------ q4 ------------------------------



-- ------------------------------ q5 ------------------------------



-- ------------------------------ q6 ------------------------------



-- ------------------------------ q7 ------------------------------



-- ------------------------------ q8 ------------------------------



-- ------------------------------ q9 ------------------------------



-- ------------------------------ q10 -----------------------------

