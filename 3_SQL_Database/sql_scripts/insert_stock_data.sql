USE stock_market_project;

INSERT INTO stocks (stock_symbol, company_name, sector)
VALUES
('RELIANCE.NS', 'Reliance Industries', 'Energy'),
('TCS.NS', 'Tata Consultancy Services', 'Information Technology'),
('INFY.NS', 'Infosys', 'Information Technology'),
('HDFCBANK.NS', 'HDFC Bank', 'Banking'),
('ICICIBANK.NS', 'ICICI Bank', 'Banking')
ON DUPLICATE KEY UPDATE
company_name = VALUES(company_name),
sector = VALUES(sector);

INSERT INTO portfolio 
(investor_id, stock_symbol, quantity, buy_price, buy_date)
VALUES
(1, 'RELIANCE.NS', 10, 2500.00, '2024-01-10'),
(1, 'TCS.NS', 5, 3500.00, '2024-02-15'),
(1, 'INFY.NS', 8, 1400.00, '2024-03-20'),
(1, 'HDFCBANK.NS', 12, 1550.00, '2024-04-05'),
(1, 'ICICIBANK.NS', 15, 1050.00, '2024-05-12');