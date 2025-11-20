.PHONY: up migrate lint build-apk

up:
	docker-compose up --build

migrate:
	alembic -c alembic.ini upgrade head

lint:
	# add your lint commands here, e.g., flake8 or eslint
	echo "Run linters locally (flake8/eslint)"

build-apk:
	@echo "APK build must be run on a machine with Android SDK/React Native environment."
	@echo "See instructions in README for building the Android artifact."
