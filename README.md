# Conduit Test Automation Framework (UI & API)

![CI Tests](https://github.com)

## О проекте (Overview)
Автоматизированный тестовый фреймворк для веб-приложения **RealWorld (Conduit)**, демонстрирующий подход **Hybrid Testing** (подготовка тестового окружения через REST API с последующей проверкой в браузере), полную изоляцию данных для параллельного прогона и CI/CD.

## Стек (Tech Stack)
* **Язык и менеджер пакетов:** Python 3.10, `uv`
* **UI-автоматизация:** Playwright (`pytest-playwright`)
* **API-автоматизация и валидация:** `httpx`, Pydantic v2, `pydantic-settings`
* **Тест-раннер и отчетность:** Pytest, `pytest-xdist`, Allure Report
* **Качество кода и инфраструктура:** Ruff, Docker, Docker Compose, GitHub Actions

## Архитектура (Architecture)
* `pages/` — паттерн **Page Object Model** (строгое разделение действий и проверок `expect`).
* `conduit_api/` — HTTP-клиент на базе `httpx` с управлением сессией и авторизацией по JWT-токену.
* `models/` — валидация контрактов API и моделей тестовых данных через Pydantic.
* `tests/` — разделение тестов на `ui/` и `api/` с маркировкой `@pytest.mark`.
* `utils/` — конфигурация окружения (`pydantic-settings`) и генератор уникальных пользователей (`Faker` + `uuid4`).

## Запуск (Getting Started)

### 1. Локальный запуск
1. Скопируйте шаблон переменных окружения и при необходимости настройте его:
   ```bash
   cp .env.example .env
   ```
2. Установите зависимости и браузер Chromium:
   ```bash
   uv sync
   uv run playwright install chromium
   ```
3. Запустите тесты в 4 параллельных процесса:
   ```bash
   uv run pytest -n 4
   ```
4. Сгенерируйте и откройте отчет Allure:
   ```bash
   allure serve allure-results
   ```

### 2. Запуск в Docker
Запуск всего набора тестов в изолированном контейнере одной командой:
```bash
docker compose up --build
```
