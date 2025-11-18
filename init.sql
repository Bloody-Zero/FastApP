-- Создание дополнительного пользователя БД
CREATE USER IF NOT EXISTS 'fastapi_user'@'%' IDENTIFIED BY 'fastapi_pass';
GRANT ALL PRIVILEGES ON fastapi_app.* TO 'fastapi_user'@'%';
FLUSH PRIVILEGES;