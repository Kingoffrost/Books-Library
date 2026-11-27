# Library Management System (Books-Library)

## Описание системы
Микросервисная система для управления библиотекой. Позволяет регистрировать читателей, добавлять книги и оформлять выдачу. Данные сохраняются в PostgreSQL.

## Схема архитектуры (C4 - Container)
```text
Client -> API Gateway (8080)
             |
             |-> Auth Service (8081) -> PostgreSQL (db)
             |-> Books Service (8082) -> PostgreSQL (db)
             |-> Loans Service (8083) -> Books Service
             
Все сервисы также взаимодействуют с Redis (кэш) для снижения нагрузки на БД.