Запуск приложения:
1. Настроить .env файл, необходимые параметры взять в .env.sample
2. Создать(скачать) образ БД postgres в docker 
3. Создать образ приложения в docker - build -t install_biz .
4. Создать сеть в докере - docker network create <имя сети> 
4. Запустить контейнер postgres - docker run -d --network <имя сети> --name postgres -e POSTGRES_DB=InstallBiz -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=<пароль> -p 5432:5432 postgres:16
5. Запустить контейнер приложения - docker run -d --network <имя сети> --name app_install_biz -p 8000:8000 -e DATABASE_HOST=postgres -e DATABASE_PORT=5432 -e POSTGRES_DB=InstallBiz -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=<пароль> install_biz
6. Выполнение миграций - docker exec -it app_install_biz alembic upgrade head