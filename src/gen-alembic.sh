#!/bin/bash
. .env

cat > alembic.ini << EOF
[alembic]
script_location = %(here)s/migration
file_template = %%(rev)s_%%(slug)s
version_locations = migration/versions/dev
sqlalchemy.url = postgresql://${PG_USER}:${PG_PASS}@${PG_HOST}:${PG_PORT}/${PG_NAME}

prepend_sys_path = .
path_separator = os

[post_write_hooks]
[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARNING
handlers = console
qualname =

[logger_sqlalchemy]
level = WARNING
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S
EOF


cat > alembic_tests.ini << EOF
[alembic]
script_location = %(here)s/migration
file_template = tests_%%(rev)s_%%(slug)s
version_locations = migration/versions/tests
sqlalchemy.url = postgresql://${PG_USER}:${PG_PASS}@${PG_HOST}:${PG_PORT}/${PG_TEST_NAME}


prepend_sys_path = .
path_separator = os

[post_write_hooks]
[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARNING
handlers = console
qualname =

[logger_sqlalchemy]
level = WARNING
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S

EOF