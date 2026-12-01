# Auditoría de reactivación y continuidad interagencial
2026-12-01 · v0.1 · D-A33 aprobada; recomendaciones no canonizadas.

## Línea base
Commit 86fcfaffb4dbfbd4177a5c9f5cf8f039c4e693a7; main y prototipo/framework-v5.1.0 coincidían al inicio. Framework V5.1.0, INTEGRATE N3, PH/IT/AT. Claude documentó el ciclo anterior; ChatGPT reconstruye desde Git, no desde memoria privada de Claude. La autoridad permanece en el humano.

## Matriz de continuidad
| Dimensión | Evidencia | Estado / acción |
|---|---|---|
| Identidad y propósito | D-A01–04 | Recuperados; preservar catálogo y pedagogía |
| Gobierno | D-A01–32 | 29 no sustituidas ni diferidas, D-A06 y D-A12 sustituidas, D-A26 diferida |
| Canon | D-A27, spec y plantilla v0.3 | Recuperados; no modificar sin autorización |
| Kit previo | Manifest 2026-10-10 | 26/26 rutas y tamaños coincidentes; SHA-256 pendientes |
| Datos | Dos JSON | 101 registros cada uno, IDs y nombres científicos coincidentes; exactitud clínica no auditada |
| Código | index.html | 12 usos de innerHTML; interpolación de búsqueda; riesgo XSS por comprobar; segmentación escolar no localizada |
| Archivo | tag histórico | apunta a adbb520; copia 99 y /legado/ pendientes |
| Calidad | tests y package-lock presentes | No ejecutados; workflows propios inactivos |
| Gates | cierre 2026-10-10 | G1/G3/G10/G13 verdes; G2/G4/G5/G6/G11/G12 amarillos; G7/G8/G9/G14 rojos; sin recanonizar |
| Continuidad | D-A33 | Evidencia inicial Claude→ChatGPT, sin prueba de retorno |

## Conciliación
La bitácora histórica refleja un momento anterior al merge; D-A31, D-A32 y cierre posterior prevalecen para rama y excepción. README referencia hasta D-A30 aunque registro alcanza D-A32. No reescribir históricos ni manifest. D-A30 supera entrega ZIP, no expediente portable. Registro v1.0 intacto; sucesor v1.1 agrega D-A33 en formato provisional sin anticipar migración canónica al Bloque 4.

## Protocolo experimental propuesto (no canon)
1. Fijar commit y fuentes de activación; distinguir decisiones, propuestas y evidencias.
2. Reconstruir identidad, restricciones, estado técnico, backlog y dudas sin memoria compartida.
3. Comparar con fuentes originales y registrar omisiones, contradicciones y correcciones.
4. Someter acciones materiales al humano; trabajar en rama, no fusionar sin autorización.
5. Entregar kit por referencia (D-A30); un receptor independiente reconstruye y contrasta decisiones, canon, gates y pendientes.
6. Validar retorno y pérdidas; solo entonces considerar transferencia simétrica reversible. Transferencia candidata al maestro requiere autorización posterior.

## Próximo bloque
P0: verificar SHA-256 del kit anterior, ejecutar pruebas Framework, auditar seguridad MVP. FICHA-4: autorización anamú (D-A25), A1–A6, candidato caleidoscópico, identificador, T-004; considerar v0.4 y segundo caso alimentario antes de v1.0. Ninguna decisión se presume aprobada.

## Límites
No se ejecutaron pruebas de navegador o software, auditoría clínica ni verificación criptográfica independiente. Reconocimiento experimental no demuestra equivalencia de modelos, interoperabilidad automática ni reversibilidad. No modificar datos, código, canon ni main.
