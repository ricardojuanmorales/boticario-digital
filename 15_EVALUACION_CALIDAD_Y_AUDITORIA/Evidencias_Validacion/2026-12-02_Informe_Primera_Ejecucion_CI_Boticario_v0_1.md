# Primera ejecución CI Boticario · evidencia operacional
Fecha: 2026-12-02 · v0.1 · Ruta C · D-A33 · G9 permanece abierto.
Commit probado: 2e699d03094950a36ede4414c77a091afb1b821e. Rama prototipo/framework-v5.1.0. Ejecución [46892783899](https://github.com/ricardojuanmorales/boticario-digital/actions/runs/46892783899): completed, success.
## Resultados observados en jobs y logs
| Job | ID | Resultado |
|---|---|---|
| Framework Node 22 | 143501046979 | PASS: npm ci, typecheck, build, 8 suites / 30 tests, audit |
| Framework Node 24 | 143501046942 | PASS: npm ci, typecheck, build, 8 suites / 30 tests, audit |
| MVP | 143501046495 | PASS: 8 comprobaciones estructurales y sintaxis |
| Continuidad | 143501047162 | PASS: 26 SHA-256, manifiesto preservado, dos ZIP de 15 entradas únicas, descompresión y CRC |
Las dos pruebas nuevas boticario-portable.test.ts pasaron en ambos entornos: stageImport, stagePortableZipImport, igualdad de proyecto y roundtrip JSON/ZIP. No prueban la interfaz ni persistencia real del expediente.
## Riesgos y límites
npm ci reportó 6 vulnerabilidades (3 moderadas, 3 altas) en el árbol completo; npm audit --omit=dev --audit-level=moderate reportó 0 en ambos entornos. Investigar avisos concretos; no ejecutar npm audit fix --force sin autorización. MVP: 86 refs vacías, 6 de riesgo alto; 12 apariciones innerHTML. No se ha probado navegador, XSS, accesibilidad integral, ni seguridad de menores, ni validez clínica. Auditorías del Framework son las incluidas en su código, no certificaciones externas. Acciones v4 y runner móvil: hardening pendiente.
## Continuidad
El primer intento anterior no actualizó rama; hoy se creó commit con cuatro archivos y se comprobó el run. Main permaneció en 86fcfaffb4dbfbd4177a5c9f5cf8f039c4e693a7 antes y después del commit CI; ningún despliegue nuevo observado. Se registra esta evidencia únicamente en rama de trabajo. El nuevo commit documental disparará otra ejecución por la regla push; no atribuirle resultados del run anterior. Reproducibilidad operacional demostrada para suite automatizada en los dos entornos; transferencia de retorno y gates G7/G8/G9 pendientes.
