#!/bin/bash

sudo docker-compose exec auth_service alembic upgrade head

sudo docker-compose exec auth_service alembic -c alembic_tests.ini upgrade head

echo
echo "BE CAREFUL! 
 You should watch out for desynchronization! 
 In that case run alembic-revision.sh and alembic-ubgrade-head.sh again.
 Or fix it by yourself :P"