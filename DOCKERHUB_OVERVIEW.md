# PDF2Markdown

Convierte archivos PDF con texto a Markdown (`.md`) desde el navegador. Sube un PDF, revisa la vista previa y descarga el resultado. La app procesa los archivos en memoria. Los PDF escaneados sin capa de texto requieren OCR previo.

## Inicio rápido

Usa Docker Engine o Docker Desktop con contenedores Linux en `linux/amd64`.

```bash
docker pull alejandroromeroa/pdf2markdown:latest
docker run -d --name pdf2markdown -p 127.0.0.1:8502:8502 \
  alejandroromeroa/pdf2markdown:latest
```

Abre [http://localhost:8502](http://localhost:8502). Selecciona un PDF y pulsa **Descargar Markdown** para guardar la conversión completa.

| Etiqueta | Imagen |
| --- | --- |
| `latest` | Alpine 3.25.1 y Python 3.14.11, versión estable actual. |
| `alpine-3.25.1-20261222` | Etiqueta versionada de esta actualización de mantenimiento. |
| `1.0.1` | Versión anterior sobre Debian 13. |
| `beta-alpine` | Beta histórica de Alpine 3.25. |

## Actualización del 22 de diciembre de 2026

La imagen aplica siete actualizaciones de Alpine 3.25, entre ellas BusyBox `1.38.0-r13`, APK Tools `3.0.14-r0` y SQLite `3.54.1-r1`. Ejecuta la aplicación sin privilegios de root, con UID/GID `10001:10001`. Pasaron las cuatro pruebas de conversión y las comprobaciones HTTP de la página principal y del endpoint de salud.

Docker Scout registró **0 críticas, 0 altas, 1 media y 0 bajas**. La alerta media `CVE-2026-137940` sigue abierta en Pillow `13.0.0`. [Aviso de Pillow](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9)

```bash
docker scout cves --platform linux/amd64 \
  registry://alejandroromeroa/pdf2markdown@sha256:c1da9fc2f67e0c1c59acc72c458374412320fb4e9050ab6c03504fada736c05c
```

El ejemplo limita el acceso a localhost. Para acceso remoto, usa HTTPS, autenticación y límites de recursos. La auditoría describe el perfil de ejecución restringido que pasó las pruebas.

[Código, documentación y licencia GPL-3.0](https://github.com/aguilarbucket/pdf2markdown) · [Auditoría de Docker Scout](https://github.com/aguilarbucket/pdf2markdown/blob/main/docs/scout-audit/2026-12-22.md)
