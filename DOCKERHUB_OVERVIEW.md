# PDF2Markdown

Convierte archivos PDF con texto a Markdown (`.md`) desde el navegador. Sube un PDF, revisa el resultado y descárgalo. La app se ejecuta en tu propio contenedor y procesa los archivos en memoria.

## Inicio rápido

Requisitos: Docker Engine o Docker Desktop con contenedores Linux, plataforma `linux/amd64`.

```bash
docker pull alejandroromeroa/pdf2markdown:1.0.1
docker run -d --name pdf2markdown -p 127.0.0.1:8502:8502 alejandroromeroa/pdf2markdown:1.0.1
```

Abre [http://localhost:8502](http://localhost:8502). Selecciona un PDF, comprueba la vista previa y pulsa **Descargar Markdown**. La descarga contiene el texto completo de la conversión, aunque la vista previa esté recortada.

Los PDF escaneados sin capa de texto requieren OCR previo. La extracción de tablas o páginas con maquetación compleja depende del PDF de origen.

## Etiquetas

| Etiqueta | Uso |
| --- | --- |
| `1.0.1` | Versión estable validada sobre Debian, recomendada para instalaciones reproducibles. |
| `latest` | Apunta a la versión estable actual. |
| `1.0.0` | Versión anterior, conservada para reversión. |
| `beta-alpine` | Candidata separada sobre Alpine 3.25, disponible para pruebas en `linux/amd64`. |

Para detenerlo usa `docker stop pdf2markdown`. Para actualizarlo, descarga la versión elegida, elimina el contenedor detenido con `docker rm pdf2markdown` y vuelve a ejecutar el comando de inicio con esa etiqueta. La aplicación no conserva una biblioteca de documentos en el contenedor.

## Probar Alpine junto a la estable

```bash
docker pull alejandroromeroa/pdf2markdown:beta-alpine
docker run --rm --name pdf2markdown-beta -p 127.0.0.1:8503:8502 alejandroromeroa/pdf2markdown:beta-alpine
```

Abre [http://localhost:8503](http://localhost:8503). El puerto distinto permite probar la beta y la estable en el mismo host.

### Resultados de seguridad por imagen

| Imagen auditada · `linux/amd64` | Críticas | Altas | Medias | Bajas | Total bruto |
| --- | ---: | ---: | ---: | ---: | ---: |
| `1.0.1` · Debian 13 | 0 | 1 | 1 | 27 | 29 |
| `beta-alpine` · Alpine 3.25 | 0 | 0 | 0 | 0 | 0 |

En Debian, la única alta se asocia a un módulo Perl que se comprobó ausente, y la media corresponde a un aviso disputado de GNU tar. La beta usa BusyBox y carece de los paquetes `perl-base` y GNU tar. Estos resultados de Scout corresponden a los digests auditados el 11 de diciembre de 2026. [Comparación completa y evidencia](https://github.com/aguilarbucket/pdf2markdown/blob/maintenance/pdf2markdown-beta-alpine/docs/scout-audit/2026-12-11-alpine.md).

## Seguridad y código fuente

- El comando de ejemplo publica el puerto solo en `127.0.0.1`. Para acceso remoto, usa HTTPS, autenticación y límites de recursos. Trata los PDFs de origen desconocido como archivos no confiables.
- La imagen `1.0.1` ejecuta la app sin privilegios de root. Para repetir el análisis exactamente sobre esa publicación:

```bash
docker scout cves --platform linux/amd64 registry://alejandroromeroa/pdf2markdown@sha256:f6ea9ce32700ef0d83071f5ffeb818866a4598db42c35c48c8176d6ae602157d
```

- [Código, documentación y licencia GPL-3.0](https://github.com/aguilarbucket/pdf2markdown) · [Auditoría de Docker Scout](https://github.com/aguilarbucket/pdf2markdown/blob/main/docs/scout-audit/2026-12-11.md).
