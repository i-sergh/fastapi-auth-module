#!/bin/bash

if [ -z "$1" ]; then
    echo "Ошибка: не указан комментарий"
    exit 1
fi

sudo docker-compose exec auth_service alembic revision --autogenerate -m "$1"

sudo docker-compose exec auth_service alembic -c alembic_tests.ini revision --autogenerate -m "$1 TESTS"



