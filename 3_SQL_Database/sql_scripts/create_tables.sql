USE stock_market_project;

CREATE TABLE IF NOT EXISTS stocks (
    stock_id INT AUTO_INCREMENT PRIMARY KEY,
    stock_symbol VARCHAR(20) NOT NULL UNIQUE,
    company_name VARCHAR(100) NOT NULL,
    sector VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS stock_prices (
    price_id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    stock_symbol VARCHAR(20) NOT NULL,
    open_price DECIMAL(12,2),
    high_price DECIMAL(12,2),
    low_price DECIMAL(12,2),
    close_price DECIMAL(12,2),
    volume BIGINT,
    FOREIGN KEY (stock_symbol) REFERENCES stocks(stock_symbol)
);

CREATE TABLE IF NOT EXISTS technical_indicators (
    indicator_id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    stock_symbol VARCHAR(20) NOT NULL,
    daily_return DECIMAL(12,6),
    moving_average_20 DECIMAL(12,2),
    moving_average_50 DECIMAL(12,2),
    rsi DECIMAL(12,2),
    macd DECIMAL(12,6),
    signal_line DECIMAL(12,6),
    volatility DECIMAL(12,6),
    FOREIGN KEY (stock_symbol) REFERENCES stocks(stock_symbol)
);

CREATE TABLE IF NOT EXISTS portfolio (
    portfolio_id INT AUTO_INCREMENT PRIMARY KEY,
    investor_id INT NOT NULL,
    stock_symbol VARCHAR(20) NOT NULL,
    quantity INT NOT NULL,
    buy_price DECIMAL(12,2) NOT NULL,
    buy_date DATE NOT NULL,
    FOREIGN KEY (stock_symbol) REFERENCES stocks(stock_symbol)
);

CREATE TABLE IF NOT EXISTS predictions (
    prediction_id INT AUTO_INCREMENT PRIMARY KEY,
    date DATE NOT NULL,
    stock_symbol VARCHAR(20) NOT NULL,
    predicted_price DECIMAL(12,2),
    predicted_trend VARCHAR(20),
    confidence_score DECIMAL(5,2),
    signal VARCHAR(20),
    model_name VARCHAR(50),
    FOREIGN KEY (stock_symbol) REFERENCES stocks(stock_symbol)
);