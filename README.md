# DocuFlow — DevOps Unidad 2
Catálogo documental administrativo ficticio. IACC, Semana 6, Set A. No contiene documentos reales ni datos personales.

## Arquitectura
Navegador → localhost:8080 → Nginx (frontend:80) → red bridge docuflow → Flask/Gunicorn (api:5000). Solo el frontend publica un puerto. Nginx actúa como proxy inverso para /health y /api/documentos; usa el nombre DNS `api`, no localhost. Los registros son simulados en memoria, sin base de datos. El volumen de configuración es de solo lectura.

## Requisitos
Docker Desktop con motor Linux, Docker Compose, Git, GitHub CLI (opcional), editor y navegador. No se requiere instalar Python localmente.

## Instalación y ejecución (PowerShell)
Desde la raíz del proyecto:
```powershell
Copy-Item .env.example .env
 docker compose config
 docker compose up -d --build --wait
 docker compose ps
```
Abrir http://localhost:8080. El puerto puede cambiarse en .env si está ocupado.

## Pruebas
```powershell
docker compose exec api python -m pytest -v -p no:cacheprovider
curl.exe -fsS http://localhost:8080/health
curl.exe -fsS http://localhost:8080/api/documentos
docker compose exec frontend wget -qO- http://api:5000/health
docker compose logs --tail=30 frontend api
docker stats --no-stream
```
Esperado: ocho documentos, cuatro categorías, seis vigentes; health status ok; cuatro pruebas aprobadas. Buscar DOC-001 y filtrar por categoría en la interfaz. El puerto interno 5000 no se publica.

## Detención
```powershell
docker compose down
docker compose ps -a
```

## CI y despliegue controlado
El workflow `.github/workflows/ci-pipeline.yml` se activa en push y pull request hacia main, y manualmente. Valida Compose, construye las imágenes, ejecuta pruebas Flask, inicia el entorno temporal, prueba HTTP a través de Nginx y muestra el comando de despliegue simulado solo si las etapas anteriores pasan. No despliega en servidores externos. El runner elimina sus recursos al terminar. La estrategia elegida es entrega continua con aprobación manual para el despliegue local. Blue-Green y Canary son alternativas futuras que requerirían versiones paralelas y control de tráfico. Para revertir, recuperar un commit validado y reconstruir con Compose (las etiquetas base mutables pueden variar; fijar digests es una mejora).

## Seguridad
.env se excluye de Git; .env.example solo contiene parámetros ficticios/no sensibles. No se requieren secretos. La API no se expone al host, se ejecuta con usuario no root y el frontend se limita a loopback. El montaje de configuración es de solo lectura. No se publican datos reales. En producción serían necesarios TLS, autenticación, gestión de secretos y revisión de vulnerabilidades.

## Evidencias
Consultar `evidencias/README.md`. Registrar resultados reales y añadir capturas al informe institucional.

## Referencias
IACC (2026), material DevOps semanas 4–6. Docker Docs: https://docs.docker.com/compose/ ; GitHub Docs: https://docs.github.com/actions ; Flask: https://flask.palletsprojects.com/ .
