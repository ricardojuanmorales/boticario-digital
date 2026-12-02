# Bitácora de reactivación · Fase 0

Fecha: 2026-12-02 · Boticario Digital 101 · Framework V5.1.0 · INTEGRATE N3 · PH/IT/AT.

## Secuencia
- Auditoría inicial del repositorio, decisiones y kit de octubre.
- D-A33 aprobada por humano; registro v1.1 y matriz en 1eb8a1b.
- 26/26 huellas verificadas (267430 bytes); informe d1cf09e.
- Auditoría técnica estática d165c13; bloqueo DNS/instalación.
- Ruta C aprobada; primer intento de escritura no persistió; reanudación comprobó ausencia, commit 2e699d0 creó workflow y pruebas.
- Informe 48a31ff; dos ejecuciones CI exitosas.

Base histórica: 86fcfaffb4dbfbd4177a5c9f5cf8f039c4e693a7. Base del cierre: 48a31ffd8222353f1994b6dff68c17eb1ce3e83c, rama prototipo/framework-v5.1.0. Main permanece en base histórica. CI sin despliegue: [primera ejecución](https://github.com/ricardojuanmorales/boticario-digital/actions/runs/46892783899) y [segunda](https://github.com/ricardojuanmorales/boticario-digital/actions/runs/46893036858), ambas 4/4 exitosas. Primera: 30/30 pruebas en Node 22 y 24, incluidos dos expedientes reales; 26 SHA-256 y CRC de ambos ZIP; ocho comprobaciones MVP. Segunda: cuatro jobs exitosos, sin inspección individual de logs.

## Incidencias y correcciones
Límite de llamadas al verificar hashes: lotes 7/7/7/5. Consulta de rama con ruta inválida: listado de ramas. Escritura CI interrumpida: se verificó estado antes de repetir. DNS local: CI independiente. Diferencias históricas bitácora/merge y excepción: prevalecen D-A31/D-A32, sin reescritura. No se efectuó auditoría clínica ni explotación.
## Matriz de continuidad
| Dimensión | Estado |
|---|---|
| Identidad, decisiones, siguiente bloque | Recuperados |
| Integridad | 26/26 y CI |
| Operacional | Suite y roundtrip superados, no navegador |
| Agencia humana | D-A33 y Ruta C autorizadas |
| Retorno | Pendiente |

G7/G8/G9/G14 rojos; G2/G4/G5/G6/G11/G12 amarillos; G1/G3/G10/G13 verdes, sin recanonización. R-01 abierto; 86/101 refs vacías, 6/8 de riesgo alto; 12 usos textuales innerHTML, riesgo XSS sin explotación; sin schema de plantas. Seis vulnerabilidades del árbol completo (3 altas/3 moderadas), cero reportadas por auditoría de producción; identificar avisos antes de actualizar. Acciones v4 no fijadas por SHA; runner y versiones menores móviles. Falta navegador, accesibilidad integral, seguridad escolar, exactitud clínica, licencias y custodia, archivo 99 y /legado/. Expediente v1.1 contiene D-A01–30; faltan D-A31–33; no actualizar sin conciliación y autorización. Retorno a Claude pendiente; no equivale a transferencia simétrica reversible validada.

FICHA-4: presentar una decisión por vez: activación del anamú (D-A25, sin confundir con autorización de publicación), A1–A4 forma, A5–A6 estructura, candidato caleidoscópico semilla en latencia, identificador de especie, T-004 protocolo cierre V5 y decisión v0.4 versus v1.0/segundo caso jengibre. Propuesta no aprobada: v0.4 y segundo caso. Preservar canon y versiones previas; no publicar ni fusionar sin autorización. Resolver seguridad G7/G9 antes de implementar pedagogía.

