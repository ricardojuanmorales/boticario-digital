# Auditoría técnica y reproducibilidad operacional · Boticario Digital 101
Fecha: 2026-12-01 · v0.1 · evidencia de D-A33 · estado: parcial, no cierre de gates.

## Línea base y alcance
Rama prototipo/framework-v5.1.0, commit d1cf09e66b1492ea199a89e631d6df4cd4120c1a; main 86fcfaffb4dbfbd4177a5c9f5cf8f039c4e693a7. Lectura de archivos por integración GitHub. Entorno local: Node 22.16.0, npm 10.9.2, Git 2.47.3. git ls-remote falló por DNS de github.com. No fue posible clonar ni instalar dependencias; no se ejecutaron build, Vitest, AJV, auditorías npm ni navegador.

## Framework
package.json y package-lock.json presentes, versión 5.1.0, lockfile v3, 150 entradas incluyendo raíz; dependencias directas de producción React y React DOM 19.2.7, fflate 0.8.3. Entradas con resolved tienen integrity. Node >=22 <27. Siete archivos de pruebas; 28 pruebas satisfactorias reportadas históricamente en bitácora, no reproducidas. Workflow verify inactivo: Node 22/24, npm 11.19.0, npm ci --ignore-scripts, npm run verify. Arquitectura por dominio, aplicación, puertos, adaptadores y presentación; revisión estática, no auditoría ejecutada. README técnico conserva deuda de lockfile ya presente.

## Expedientes
JSON v1.0 y v1.1 parseados, project id boticario-digital-101, INTEGRATE, frameworkVersion 5.1.0, packageVersion 0.1.0. v1.0: 19 decisiones, 4 portafolio, 1 transferencia; v1.1: 30, 10, 4. Ambos 0 invocaciones y 0 eventos caleidoscópicos. En cada ZIP se leyó directorio central: 15 entradas (8 archivos de estado y 7 schemas), método deflate 8, cabeceras locales válidas y fin del directorio consistente. No se descomprimió, verificó CRC ni comparó contenido interno con JSON ni se ejecutó importación. D-A33 no está incorporada al expediente v1.1; conciliar 30 entradas con registro de 32 decisiones, sin asumir equivalencia uno a uno.

## MVP: pruebas ejecutadas
| Prueba | Resultado |
|---|---|
| 101 registros en cada JSON | PASS |
| 101 IDs únicos en cada JSON | PASS |
| Nombres científicos coincidentes por ID | PASS |
| Familias coincidentes por ID | PASS |
| 25 campos uniformes en plantas.json | PASS |
| Riesgos pertenecen a categorías previstas | PASS |
| Nombres comunes/científicos no vacíos | PASS |
| Único script inline compila mediante Function (sin ejecutarlo) | PASS |

85 bajo, 8 moderado, 8 alto; 202 preparaciones, 436 indicaciones. refs vacío en 86/101 registros; 15 con referencias; 6/8 de riesgo alto sin refs. Esto describe datos, no calidad científica. Inspección estática: 12 apariciones textuales de innerHTML (11 líneas de asignación identificadas por inspección de líneas); línea 557 interpola búsqueda en HTML, riesgo XSS sin explotación ni prueba navegador. No se localizaron términos de modo escolar; no se demuestra ausencia total de control. Google Fonts externo; offline no probado. No hay schema específico de plantas localizado. G7/G8/G9 permanecen abiertos.

## Reproducción pendiente
En clon con commit base disponible: git switch --detach d1cf09e66b1492ea199a89e631d6df4cd4120c1a; cd apps/framework-v5; usar Node 22 o 24 y npm 11.19.0 según workflow; npm ci --ignore-scripts; npm run verify. Registrar versiones, códigos de salida y logs. Probar importación real de ambos paquetes JSON/ZIP en staging, validar con AJV, exportar y comparar significado (sin exigir igualdad de timestamps). Desde raíz servir con python3 -m http.server 8080; probar catálogo, búsqueda, fichas, filtros, errores de carga, navegación teclado y móvil, controles de audiencia y XSS en entorno aislado. No activar CI ni desplegar sin autorización. Priorizar mitigación G7/G9 antes de publicar cambios. Revisar referencias de las ocho plantas de alto riesgo.

## Dictamen
Reproducibilidad estructural parcial demostrada; operacional completa no demostrada. No modificar código, datos, manifiesto heredado, gates ni main. Informe nuevo en cartapacio 15; no sustituye auditoría clínica o de accesibilidad. Próximo paso: ejecutar suite completa en entorno conectado y reconciliar expediente, luego FICHA-4.
