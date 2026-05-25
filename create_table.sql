-- Пересоздаем таблицы, если они существовали (для воспроизводимости)
DROP TABLE IF EXISTS fact_actual;
DROP TABLE IF EXISTS fact_budget;
DROP TABLE IF EXISTS dim_pnl_structure;

-- 1. Справочник статей P&L
CREATE TABLE dim_pnl_structure (
    article_id INT PRIMARY KEY,
    l1_class VARCHAR(50) NOT NULL,    -- Revenue / Expense
    l2_group VARCHAR(100) NOT NULL,   -- Core Revenue, COGS, OPEX, Taxes
    l3_article VARCHAR(100) NOT NULL, -- Конкретная статья (Online Sales, Payroll...)
    report_order INT NOT NULL         -- Порядок сортировки в отчете
);

-- 2. Таблица Бюджета (План - ежемесячный)
CREATE TABLE fact_budget (
    budget_id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    article_id INT REFERENCES dim_pnl_structure(article_id),
    budget_value DECIMAL(15, 2) NOT NULL
);

-- 3. Таблица Факта (Ежедневные транзакции)
CREATE TABLE fact_actual (
    transaction_id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    article_id INT REFERENCES dim_pnl_structure(article_id),
    actual_value DECIMAL(15, 2) NOT NULL,
    description VARCHAR(255)
);