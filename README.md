# Books-Library
## Описание
Сервис для учёта книг в библиотеке.
## Возможности
- учёт книг

## Конфликт и его разрешение
В ветке fix/conflict-demo и в main одновременно изменена строка статуса в project-notes.md. При merge возник конфликт. Исправлен вручную, создан коммит fix: resolve merge conflict in project-notes.

# Library Management System (Books-Library)

## Описание системы
Микросервисная система для управления библиотекой. Позволяет регистрировать читателей, добавлять книги и оформлять выдачу. Данные сохраняются в PostgreSQL.

## Схема архитектуры (C4 - Container)
Client -> API Gateway (8080) -> Auth Service (8081) -> PostgreSQL (db)
                            -> Books Service (8082) -> PostgreSQL (db)
                            -> Loans Service (8083) -> Books Service
                                                    -> Redis (кэш)

## Обоснование выбора Redis
Redis используется как кэш для снижения нагрузки на базу данных. Часто запрашиваемые данные (список книг) могут кэшироваться в Redis, чтобы не делать лишние запросы к PostgreSQL. Это ускоряет отклик системы.

## Список сервисов
- **gateway** (порт 8080) — API Gateway, маршрутизирует запросы.
- **auth-service** (порт 8081) — регистрация пользователей.
- **books-service** (порт 8082) — управление книгами.
- **loans-service** (порт 8083) — оформление выдачи.
- **db** (порт 5432) — PostgreSQL 16.
- **redis** (порт 6379) — кэш.

## Используемые технологии
Python 3.9, Docker, Docker Compose, PostgreSQL 16, Redis, REST API.

## Инструкция запуска
1. Запустить Docker Desktop.
2. Выполнить в корне проекта: `docker compose up -d --build`
3. Проверить статус: `docker compose ps`

## Проверка (curl)
1. Создать пользователя:
   `curl.exe -X POST http://localhost:8080/users -H "Content-Type: application/json" -d '{\"name\": \"Иван\"}'`
2. Добавить книгу:
   `curl.exe -X POST http://localhost:8080/books -H "Content-Type: application/json" -d '{\"title\": \"Война и мир\", \"author\": \"Толстой\"}'`
3. Выдать книгу (взаимодействие сервисов):
   `curl.exe -X POST http://localhost:8080/loan -H "Content-Type: application/json" -d '{}'`