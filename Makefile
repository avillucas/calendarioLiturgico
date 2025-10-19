# Makefile para el proyecto Calendario Litúrgico

.PHONY: help build test coverage lint dev clean scraper

help: ## Mostrar ayuda
	@echo "Comandos disponibles:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

build: ## Construir las imágenes de Docker
	docker-compose build

test: ## Ejecutar tests
	docker-compose run --rm tests

coverage: ## Ejecutar tests con cobertura
	docker-compose run --rm coverage

lint: ## Verificar formato del código con flake8
	docker-compose run --rm lint

dev: ## Iniciar contenedor interactivo para desarrollo
	docker-compose run --rm dev

scraper: ## Ejecutar el scraper (requiere directorio contemplaciones)
	docker-compose --profile scraper run --rm scraper

clean: ## Limpiar contenedores e imágenes
	docker-compose down --rmi all --volumes --remove-orphans

logs: ## Ver logs del último contenedor ejecutado
	docker-compose logs

ps: ## Ver servicios activos
	docker-compose ps

# Comandos de desarrollo específicos
install: ## Instalar la librería en modo desarrollo
	docker-compose run --rm dev pip install -e .

wheel: ## Crear paquete wheel
	docker-compose run --rm dev python -m build

publish-test: ## Publicar en TestPyPI
	docker-compose run --rm dev python -m twine upload --repository testpypi dist/*

publish: ## Publicar en PyPI
	docker-compose run --rm dev python -m twine upload dist/*

# Comandos para GitHub Actions (local)
ci: ## Simular CI/CD pipeline localmente
	@echo "Ejecutando pipeline de CI/CD..."
	$(MAKE) lint
	$(MAKE) test
	$(MAKE) coverage
	@echo "Pipeline completado exitosamente!"

# Limpieza específica
clean-build: ## Limpiar archivos de construcción
	docker-compose run --rm dev find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	docker-compose run --rm dev find . -type f -name "*.pyc" -delete 2>/dev/null || true
	docker-compose run --rm dev rm -rf build/ dist/ *.egg-info/ .coverage htmlcov/ .pytest_cache/