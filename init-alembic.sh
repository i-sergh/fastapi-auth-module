#!/bin/bash

sudo docker-compose exec auth_service  bash /src/gen-alembic.sh

sudo docker-compose exec auth_service alembic revision --autogenerate -m "Init"

sudo docker-compose exec auth_service alembic upgrade head

sudo docker-compose exec auth_service alembic -c alembic_tests.ini revision --autogenerate -m "Init_TEST"

sudo docker-compose exec auth_service alembic -c alembic_tests.ini upgrade head