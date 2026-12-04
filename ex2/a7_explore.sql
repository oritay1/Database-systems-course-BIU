-- =====================================================================
-- Helper for A7 - NOT part of the submission.
-- Before you start: run   python3 run_all.py 6   (database = state after A6)
-- Choose the "bar_ai" connection in SQLTools, select lines, press Cmd+E Cmd+E.
-- For every section: run BEFORE, run your statement, run AFTER (same queries), compare.
-- If your statement fails, read the error message - that is part of the answer.
-- =====================================================================


-- ------------------------------ (a) ------------------------------
-- BEFORE / AFTER:
SELECT * FROM department;
SELECT emp_id, first_name, dept_id FROM employee WHERE dept_id IN (5, 50);
SELECT project_id, project_name, dept_id FROM project WHERE dept_id IN (5, 50);

-- your (a) statement here:
UPDATE department
SET dept_id = 50
WHERE name = 'Data';


-- ------------------------------ (b) ------------------------------
-- BEFORE / AFTER:
SELECT * FROM customer WHERE company_name = 'Lisbon Media';
SELECT * FROM project WHERE customer_id = 6;
SELECT * FROM assignment WHERE project_id = 8;
SELECT * FROM api_usage WHERE customer_id = 6;

-- your (b) statement here:
DELETE FROM customer
WHERE company_name = 'Lisbon Media'



-- ------------------------------ (c) ------------------------------
-- BEFORE / AFTER (run after each of the two statements):
SELECT model_id, model_name, lead_engineer_id FROM ai_model WHERE lead_engineer_id IN (17, 18);
SELECT emp_id, first_name, manager_id FROM employee WHERE emp_id = 17 OR manager_id = 17 OR emp_id = 18;
SELECT * FROM assignment WHERE emp_id = 17;
SELECT customer_id, company_name, account_manager_id FROM customer WHERE account_manager_id = 17;

-- your (c) statements here (first the update, then the delete):
UPDATE ai_model
SET lead_engineer_id = 18
WHERE model_name = 'BarEmbed';

DELETE FROM employee
WHERE emp_id = 17;


-- ------------------------------ (d) ------------------------------
-- BEFORE / AFTER:
SELECT * FROM office;
SELECT * FROM department;

-- your (d) statement here:
DELETE FROM office
WHERE city='Haifa';


-- ------------------------------ (e) ------------------------------
-- BEFORE / AFTER:
SELECT * FROM api_usage ORDER BY usage_date;
SELECT COUNT(*) FROM api_usage;

-- your (e) statement here:
DELETE FROM api_usage
WHERE usage_date<'2026-07-10';



-- ------------------------------ (f) ------------------------------
-- BEFORE / AFTER:
SELECT * FROM department;
SELECT emp_id, first_name, dept_id FROM employee WHERE dept_id = 1;
SELECT project_id, project_name, dept_id FROM project WHERE dept_id = 1;

-- your (f) statement here:
DELETE FROM department
WHERE name='Research';


-- ------------------------------ (g) ------------------------------
-- BEFORE / AFTER:
SELECT * FROM ai_model WHERE model_name = 'BarGPT-1';
SELECT project_id, project_name, model_id FROM project WHERE project_id = 3;
SELECT * FROM api_usage WHERE model_id = 1;

-- your (g) statement here:
DELETE FROM ai_model
WHERE model_name = 'BarGPT-1';




-- ------------------------------ (h) ------------------------------
-- BEFORE / AFTER:
SELECT * FROM customer WHERE company_name = 'Yam Bank';
SELECT project_id, project_name, customer_id FROM project WHERE customer_id IN (3, 30);
SELECT * FROM api_usage WHERE customer_id IN (3, 30);

-- your (h) statement here:
UPDATE customer
SET customer_id = 30
WHERE company_name = 'Yam Bank';


-- ------------------------------ (i) ------------------------------
-- BEFORE / AFTER:
SELECT * FROM employee WHERE emp_id = 99;
SELECT * FROM assignment WHERE project_id = 1;

-- your (i) statement here:
INSERT INTO assignment (emp_id, project_id, role)
VALUES (99, 1, 'Researcher');

