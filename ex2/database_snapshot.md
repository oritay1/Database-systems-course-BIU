# bar_ai - database snapshot

Generated on 2026-11-16 13:30 from the live database (run `python3 run_all.py` first to get the state after A8).

Rows per table: `ai_model` 8, `api_usage` 22, `assignment` 26, `customer` 10, `department` 6, `employee` 21, `model_type` 4, `office` 4, `project` 11

## ER diagram

Arrows go from the parent table (one) to the child table (many). Each line is labelled with the foreign-key column and its ON DELETE / ON UPDATE policy (NO ACTION = RESTRICT, the default).

```mermaid
erDiagram
    ai_model {
        int model_id PK
        varchar model_name UK
        varchar model_type FK
        date release_date
        decimal price_per_1k_tokens
        int lead_engineer_id FK
    }
    api_usage {
        int usage_id UK
        int customer_id PK,FK
        int model_id PK,FK
        date usage_date PK
        int tokens
    }
    assignment {
        int emp_id PK,FK
        int project_id PK,FK
        varchar role
        int hours_per_week
    }
    customer {
        int customer_id PK
        varchar company_name UK
        varchar country
        varchar industry
        date joined_date
        varchar tier
        int account_manager_id FK
    }
    department {
        int dept_id PK
        varchar name UK
        int office_id FK
        decimal budget
    }
    employee {
        int emp_id PK
        varchar first_name
        varchar last_name
        varchar email UK
        date hire_date
        decimal monthly_salary
        int dept_id FK
        int manager_id FK
    }
    model_type {
        varchar type_name PK
        varchar description
    }
    office {
        int office_id PK
        varchar city
        varchar country
        int capacity
    }
    project {
        int project_id PK
        varchar project_name
        int customer_id FK
        int dept_id FK
        int model_id FK
        date start_date
        date end_date
        decimal budget
    }
    employee |o--o{ ai_model : "lead_engineer_id (DEL NO ACTION, UPD NO ACTION)"
    model_type ||--o{ ai_model : "model_type (DEL NO ACTION, UPD NO ACTION)"
    customer ||--o{ api_usage : "customer_id (DEL CASCADE, UPD NO ACTION)"
    ai_model ||--o{ api_usage : "model_id (DEL RESTRICT, UPD NO ACTION)"
    employee ||--o{ assignment : "emp_id (DEL CASCADE, UPD NO ACTION)"
    project ||--o{ assignment : "project_id (DEL CASCADE, UPD NO ACTION)"
    employee |o--o{ customer : "account_manager_id (DEL SET NULL, UPD NO ACTION)"
    office ||--o{ department : "office_id (DEL NO ACTION, UPD NO ACTION)"
    department |o--o{ employee : "dept_id (DEL SET NULL, UPD CASCADE)"
    employee |o--o{ employee : "manager_id (DEL SET NULL, UPD NO ACTION)"
    customer ||--o{ project : "customer_id (DEL CASCADE, UPD NO ACTION)"
    department ||--o{ project : "dept_id (DEL RESTRICT, UPD CASCADE)"
    ai_model |o--o{ project : "model_id (DEL SET NULL, UPD NO ACTION)"
    ongoing_projects {
        int project_id
        varchar project_name
        varchar company_name
        varchar department
    }
    customer ||..o{ ongoing_projects : "VIEW reads from"
    department ||..o{ ongoing_projects : "VIEW reads from"
    project ||..o{ ongoing_projects : "VIEW reads from"
```

Dashed lines = a VIEW reading from a table (not a foreign key).

## Foreign keys and their policies

| child table | column | parent table | parent column | ON DELETE | ON UPDATE |
|---|---|---|---|---|---|
| ai_model | lead_engineer_id | employee | emp_id | NO ACTION | NO ACTION |
| ai_model | model_type | model_type | type_name | NO ACTION | NO ACTION |
| api_usage | customer_id | customer | customer_id | CASCADE | NO ACTION |
| api_usage | model_id | ai_model | model_id | RESTRICT | NO ACTION |
| assignment | emp_id | employee | emp_id | CASCADE | NO ACTION |
| assignment | project_id | project | project_id | CASCADE | NO ACTION |
| customer | account_manager_id | employee | emp_id | SET NULL | NO ACTION |
| department | office_id | office | office_id | NO ACTION | NO ACTION |
| employee | dept_id | department | dept_id | SET NULL | CASCADE |
| employee | manager_id | employee | emp_id | SET NULL | NO ACTION |
| project | customer_id | customer | customer_id | CASCADE | NO ACTION |
| project | dept_id | department | dept_id | RESTRICT | CASCADE |
| project | model_id | ai_model | model_id | SET NULL | NO ACTION |

## CHECK constraints

| table | condition |
|---|---|
| api_usage | `(tokens > 0)` |
| assignment | `((hours_per_week >= 1) and (hours_per_week <= 40))` |
| customer | `(tier in ('Basic','Pro','Enterprise'))` |
| department | `(budget >= 0)` |
| employee | `(monthly_salary > 0)` |
| office | `(capacity > 0)` |
| project | `((end_date is null) or (end_date >= start_date))` |

## Tables

### ai_model (8 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| model_id | int | NO | PK |  |  |
| model_name | varchar(60) | NO | UNIQUE |  |  |
| model_type | varchar(20) | NO | FK |  |  |
| release_date | date | YES |  |  |  |
| price_per_1k_tokens | decimal(6,4) | NO |  |  |  |
| lead_engineer_id | int | YES | FK |  |  |

| model_id | model_name | model_type | release_date | price_per_1k_tokens | lead_engineer_id |
|---|---|---|---|---|---|
| 1 | BarGPT-1 | LLM | 2022-01-10 | 0.0200 | 2 |
| 2 | BarGPT-2 | LLM | 2023-05-01 | 0.0300 | 8 |
| 3 | BarVision | Vision | 2023-11-20 | 0.0450 | 11 |
| 4 | BarVoice | Speech | 2024-06-15 | 0.0150 | 9 |
| 5 | BarEmbed | Embedding | 2024-09-01 | 0.0040 | 18 |
| 6 | BarGPT-3 | LLM | 2025-08-10 | 0.0500 | 10 |
| 7 | BarVision-Lite | Vision | 2026-11-10 | 0.0250 | 19 |
| 8 | BarGPT-3 Reasoning Ultra | LLM | 2026-11-01 | 0.0800 | 2 |

### api_usage (22 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| usage_id | int | NO | UNIQUE |  | auto_increment |
| customer_id | int | NO | PK FK |  |  |
| model_id | int | NO | PK FK |  |  |
| usage_date | date | NO | PK |  |  |
| tokens | int | NO |  |  |  |

| usage_id | customer_id | model_id | usage_date | tokens |
|---|---|---|---|---|
| 3 | 1 | 2 | 2026-08-01 | 150000 |
| 5 | 1 | 2 | 2026-10-01 | 90000 |
| 2 | 1 | 3 | 2026-07-15 | 80000 |
| 4 | 1 | 3 | 2026-09-01 | 95000 |
| 9 | 2 | 1 | 2026-10-03 | 30000 |
| 7 | 2 | 4 | 2026-08-03 | 60000 |
| 8 | 2 | 4 | 2026-09-03 | 75000 |
| 12 | 3 | 2 | 2026-08-05 | 280000 |
| 14 | 3 | 2 | 2026-10-05 | 320000 |
| 11 | 3 | 4 | 2026-07-20 | 110000 |
| 13 | 3 | 6 | 2026-09-05 | 200000 |
| 15 | 4 | 3 | 2026-07-10 | 50000 |
| 16 | 4 | 3 | 2026-08-10 | 65000 |
| 17 | 4 | 5 | 2026-09-10 | 500000 |
| 18 | 5 | 3 | 2026-08-12 | 20000 |
| 23 | 7 | 1 | 2026-09-20 | 10000 |
| 21 | 7 | 5 | 2026-07-20 | 900000 |
| 22 | 7 | 5 | 2026-08-20 | 1100000 |
| 25 | 8 | 4 | 2026-10-20 | 25000 |
| 24 | 8 | 6 | 2026-10-01 | 60000 |
| 26 | 9 | 1 | 2026-10-25 | 5000 |
| 27 | 11 | 8 | 2026-11-05 | 40000 |

### assignment (26 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| emp_id | int | NO | PK FK |  |  |
| project_id | int | NO | PK FK |  |  |
| role | varchar(30) | NO |  |  |  |
| hours_per_week | int | YES |  | 10 |  |

| emp_id | project_id | role | hours_per_week |
|---|---|---|---|
| 2 | 1 | Tech Lead | 10 |
| 2 | 12 | Tech Lead | 5 |
| 3 | 2 | Tech Lead | 8 |
| 4 | 5 | Product Manager | 15 |
| 6 | 4 | Tech Lead | 10 |
| 8 | 1 | Researcher | 30 |
| 8 | 10 | Tech Lead | 10 |
| 9 | 1 | Researcher | 20 |
| 9 | 5 | Researcher | 15 |
| 10 | 7 | Researcher | 30 |
| 10 | 10 | Researcher | 20 |
| 11 | 2 | ML Engineer | 35 |
| 11 | 3 | ML Engineer | 10 |
| 12 | 3 | Backend Developer | 25 |
| 12 | 6 | Backend Developer | 15 |
| 13 | 2 | Backend Developer | 40 |
| 14 | 5 | Product Manager | 25 |
| 14 | 11 | Product Manager | 10 |
| 15 | 11 | Account Executive | 10 |
| 18 | 4 | Data Engineer | 30 |
| 18 | 9 | Data Engineer | 10 |
| 19 | 2 | ML Engineer | 30 |
| 19 | 6 | ML Engineer | 10 |
| 20 | 7 | Research Assistant | 20 |
| 20 | 10 | Research Assistant | 20 |
| 21 | 12 | Researcher | 10 |

### customer (10 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| customer_id | int | NO | PK |  |  |
| company_name | varchar(100) | NO | UNIQUE |  |  |
| country | varchar(50) | NO |  |  |  |
| industry | varchar(50) | YES |  |  |  |
| joined_date | date | NO |  |  |  |
| tier | varchar(10) | NO |  | Basic |  |
| account_manager_id | int | YES | FK |  |  |

| customer_id | company_name | country | industry | joined_date | tier | account_manager_id |
|---|---|---|---|---|---|---|
| 1 | Galil Health | Israel | Healthcare | 2022-02-10 | Pro | 15 |
| 2 | Negev Logistics | Israel | Logistics | 2022-06-01 | Pro | 15 |
| 3 | Yam Bank | Israel | Finance | 2023-01-15 | Enterprise | 15 |
| 4 | Nordic Freight | Sweden | Logistics | 2023-04-20 | Pro | 16 |
| 5 | Andes Mining | Chile | *NULL* | 2023-09-05 | Basic | 16 |
| 7 | Kineret Retail | Israel | Retail | 2024-07-30 | Enterprise | 15 |
| 8 | Maple Learning | Canada | Education | 2025-01-08 | Basic | 16 |
| 9 | Danube Pharma | Austria | *NULL* | 2025-05-19 | Basic | 16 |
| 10 | Sahara Solar | Morocco | Energy | 2025-10-02 | Basic | 16 |
| 11 | Carmel Robotics | Israel | Robotics | 2026-11-01 | Pro | 15 |

### department (6 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| dept_id | int | NO | PK |  |  |
| name | varchar(50) | NO | UNIQUE |  |  |
| office_id | int | NO | FK |  |  |
| budget | decimal(12,2) | NO |  |  |  |

| dept_id | name | office_id | budget |
|---|---|---|---|
| 1 | Research | 1 | 2500000.00 |
| 2 | Engineering | 1 | 3000000.00 |
| 3 | Product | 2 | 900000.00 |
| 4 | Sales | 2 | 1200000.00 |
| 6 | HR | 1 | 400000.00 |
| 50 | Data | 3 | 1100000.00 |

### employee (21 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| emp_id | int | NO | PK |  |  |
| first_name | varchar(30) | NO |  |  |  |
| last_name | varchar(30) | NO |  |  |  |
| email | varchar(100) | NO | UNIQUE |  |  |
| hire_date | date | NO |  |  |  |
| monthly_salary | decimal(10,2) | NO |  |  |  |
| dept_id | int | YES | FK |  |  |
| manager_id | int | YES | FK |  |  |

| emp_id | first_name | last_name | email | hire_date | monthly_salary | dept_id | manager_id |
|---|---|---|---|---|---|---|---|
| 1 | Noa | Bar | noa.bar@bar-ai.com | 2021-01-03 | 60000.00 | *NULL* | *NULL* |
| 2 | Yonatan | Levi | yonatan.levi@bar-ai.com | 2021-02-01 | 45360.00 | 1 | 1 |
| 3 | Maya | Cohen | maya.cohen@bar-ai.com | 2021-02-15 | 40000.00 | 2 | 1 |
| 4 | Daniel | Mizrahi | daniel.mizrahi@bar-ai.com | 2021-09-01 | 32000.00 | 3 | 1 |
| 5 | Shira | Peretz | shira.peretz@bar-ai.com | 2022-01-10 | 30000.00 | 4 | 1 |
| 6 | Omer | Friedman | omer.friedman@bar-ai.com | 2022-03-01 | 31000.00 | 50 | 1 |
| 7 | Tamar | Azoulay | tamar.azoulay@bar-ai.com | 2022-05-01 | 22000.00 | 6 | 1 |
| 8 | Itai | Shapiro | itai.shapiro@bar-ai.com | 2022-06-12 | 30240.00 | 1 | 2 |
| 9 | Lior | Katz | lior.katz@bar-ai.com | 2022-08-01 | 28080.00 | 1 | 2 |
| 10 | Yael | Ben-David | yael.ben-david@bar-ai.com | 2023-01-08 | 28080.00 | 1 | 2 |
| 11 | Amit | Golan | amit.golan@bar-ai.com | 2022-04-03 | 24000.00 | 2 | 3 |
| 12 | Roni | Dahan | roni.dahan@bar-ai.com | 2023-03-19 | 21000.00 | 2 | 3 |
| 13 | Eden | Malka | eden.malka@bar-ai.com | 2025-07-01 | 14500.00 | 2 | 3 |
| 14 | Gal | Avraham | gal.avraham@bar-ai.com | 2023-10-01 | 18000.00 | 3 | 4 |
| 15 | Neta | Klein | neta.klein@bar-ai.com | 2022-11-20 | 16000.00 | 4 | 5 |
| 16 | Ido | Rosen | ido.rosen@bar-ai.com | 2025-02-02 | 12500.00 | 4 | 5 |
| 18 | Tom | Segal | tom.segal@bar-ai.com | 2024-12-01 | 13000.00 | 50 | *NULL* |
| 19 | Michal | Oren | michal.oren@bar-ai.com | 2023-06-25 | 24000.00 | 2 | 3 |
| 20 | Ariel | Nachum | ariel.nachum@bar-ai.com | 2025-03-16 | 16200.00 | 1 | 8 |
| 21 | Noam | Biton | noam.biton@bar-ai.com | 2026-11-01 | 18360.00 | 1 | 2 |
| 22 | Rotem | Hadad | rotem.hadad@bar-ai.com | 2026-11-01 | 11000.00 | 4 | 5 |

### model_type (4 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| type_name | varchar(20) | NO | PK |  |  |
| description | varchar(100) | NO |  |  |  |

| type_name | description |
|---|---|
| Embedding | Turns text into vectors, for search and retrieval |
| LLM | Large language model - text in, text out |
| Speech | Speech recognition and speech generation |
| Vision | Image and video understanding |

### office (4 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| office_id | int | NO | PK |  |  |
| city | varchar(50) | NO |  |  |  |
| country | varchar(50) | NO |  | Israel |  |
| capacity | int | NO |  |  |  |

| office_id | city | country | capacity |
|---|---|---|---|
| 1 | Ramat Gan | Israel | 250 |
| 2 | Tel Aviv | Israel | 120 |
| 3 | Haifa | Israel | 80 |
| 4 | Berlin | Germany | 40 |

### project (11 rows)

| column | type | NULL allowed | key | default | extra |
|---|---|---|---|---|---|
| project_id | int | NO | PK |  |  |
| project_name | varchar(100) | NO |  |  |  |
| customer_id | int | NO | FK |  |  |
| dept_id | int | NO | FK |  |  |
| model_id | int | YES | FK |  |  |
| start_date | date | NO |  |  |  |
| end_date | date | YES |  |  |  |
| budget | decimal(12,2) | NO |  |  |  |

| project_id | project_name | customer_id | dept_id | model_id | start_date | end_date | budget |
|---|---|---|---|---|---|---|---|
| 1 | Clinical Notes Summarizer | 1 | 1 | 2 | 2023-03-01 | 2023-12-31 | 450000.00 |
| 2 | X-Ray Triage | 1 | 2 | 3 | 2024-01-15 | 2026-10-31 | 800000.00 |
| 3 | Route Optimizer Chatbot | 2 | 2 | 1 | 2022-09-01 | 2023-06-30 | 300000.00 |
| 4 | Fraud Detection Assistant | 3 | 50 | 2 | 2023-06-01 | *NULL* | 950000.00 |
| 5 | Voice Banking | 3 | 3 | 4 | 2024-08-01 | 2025-07-31 | 400000.00 |
| 6 | Shipment Document Reader | 4 | 2 | 3 | 2024-02-01 | *NULL* | 600000.00 |
| 7 | Ore Image Analysis | 5 | 1 | 3 | 2024-05-10 | 2025-03-01 | 350000.00 |
| 9 | Smart Product Search | 7 | 50 | 5 | 2025-02-01 | *NULL* | 250000.00 |
| 10 | Tutor Bot | 8 | 1 | 6 | 2025-10-01 | *NULL* | 700000.00 |
| 11 | Call Center Insights | 2 | 3 | 4 | 2025-04-01 | *NULL* | 200000.00 |
| 12 | Warehouse Robot Planner | 11 | 1 | 8 | 2026-11-01 | *NULL* | 200000.00 |

## View: ongoing_projects (6 rows)

| project_id | project_name | company_name | department |
|---|---|---|---|
| 4 | Fraud Detection Assistant | Yam Bank | Data |
| 6 | Shipment Document Reader | Nordic Freight | Engineering |
| 9 | Smart Product Search | Kineret Retail | Data |
| 10 | Tutor Bot | Maple Learning | Research |
| 11 | Call Center Insights | Negev Logistics | Product |
| 12 | Warehouse Robot Planner | Carmel Robotics | Research |
