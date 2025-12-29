# Pokemon Fullstack Vue + Django

Полноценное приложение для коллекционирования покемонов с использованием Vue.js на фронтенде и Django REST Framework на бэкенде.

## Запуск с Docker

### Предварительные требования
- Docker
- Docker Compose

### Инструкция по запуску

1. Клонируйте репозиторий и перейдите в корневую папку проекта.

2. Соберите и запустите контейнеры:
   ```bash
   docker-compose up --build
   ```

3. Приложение будет доступно по адресам:
   - **Frontend (Vue.js)**: http://localhost:3000
   - **Backend API (Django)**: http://localhost:8000

4. Для остановки приложения нажмите `Ctrl+C` или выполните:
   ```bash
   docker-compose down
   ```

### Дополнительные команды
- Просмотр логов: `docker-compose logs`
- Пересборка: `docker-compose up --build --force-recreate`
- Очистка: `docker-compose down -v` (удалит volumes, включая базу данных)

## Структура проекта
- `API/` - Django приложения (auth, cards, cart, etc.)
- `frontend/` - Vue.js приложение
- `Dockerfile.backend` - Docker для бэкенда
- `Dockerfile.frontend` - Docker для фронтенда
- `docker-compose.yml` - Конфигурация для запуска

## Разработка без Docker
### Backend
```bash
python manage.py runserver
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Переменные окружения
Создайте файл `.env` в корне проекта с необходимыми переменными (секреты, настройки БД и т.д.).