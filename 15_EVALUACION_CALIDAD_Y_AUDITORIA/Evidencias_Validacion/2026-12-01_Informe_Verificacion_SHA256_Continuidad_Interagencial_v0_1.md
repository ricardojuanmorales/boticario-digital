# Verificación SHA-256 y reproducibilidad documental · Boticario Digital 101

Fecha: 2026-12-01 · v0.1 · Evidencia de D-A33 y D-A30 · Estado: prueba de integridad aprobada; no implica cierre de gates.

## Referencias y alcance
- Commit base: `86fcfaffb4dbfbd4177a5c9f5cf8f039c4e693a7`.
- Commit posterior a D-A33: `1eb8a1b167c510ed878e7b98a1bea50810011051`.
- Manifiesto: `00_CONTROL_MAESTRO/Manifiestos/2026-10-10_Manifest_Cierre_Sesion_Boticario_v1_0.json` (blob Git 585055cc00b28e03d91da4ce057d66e777d74724).
- 26 productos, 267430 bytes. Se recuperaron los bytes en Base64 desde el commit base y se calcularon las huellas SHA-256 con implementación JavaScript independiente, comprobada con vectores conocidos de mensaje vacío y abc. Se compararon tamaño y hash. Se trabajó en cuatro lotes de 7, 7, 7 y 5 archivos tras un límite de llamadas en la primera tentativa masiva.
- Resultado: 26/26 hashes y tamaños coincidentes; cero errores en los lotes completados. Los 26 blobs y el manifiesto son idénticos en ambos commits.

## Resultados por producto

| # | Ruta | Bytes | SHA-256 calculado (= esperado) | Resultado |
|---|---|---:|---|---|
| 1 | `00_CONTROL_MAESTRO/Control_Versiones/2026-10-09_Procedencia_Instalacion_Framework_V5_1_0_Prototipo_v0_1.md` | 3584 | `719b90d97def14931c0d382c416ea34a120a1d1e2184877488f37e748a8e67f9` | PASS |
| 2 | `00_CONTROL_MAESTRO/Manifiestos/2026-10-09_Paquete_Proyecto_Framework_Boticario_Digital_101_v1_0.json` | 15359 | `d62b5fc04cdc3759a0a298ae00ecf06a42c22e25fb641706fe6e8ee7da626d41` | PASS |
| 3 | `00_CONTROL_MAESTRO/Manifiestos/2026-10-09_Paquete_Proyecto_Framework_Boticario_Digital_101_v1_0.zip` | 11401 | `c7373dfcecf303827a095304a5fd436c4b6b2499111b96a75f946092ac089538` | PASS |
| 4 | `00_CONTROL_MAESTRO/Manifiestos/2026-10-10_Paquete_Proyecto_Framework_Boticario_Digital_101_v1_1.json` | 23532 | `390ae66d1b52fdff64ba698fa0c88a9b4339b2b57fcf3590a956661f768b4c3f` | PASS |
| 5 | `00_CONTROL_MAESTRO/Manifiestos/2026-10-10_Paquete_Proyecto_Framework_Boticario_Digital_101_v1_1.zip` | 13692 | `7c2f0b8a5a77df5da79089c4070b926dceb44ccfceba83c0377f0aa76fd5ceb5` | PASS |
| 6 | `00_CONTROL_MAESTRO/Prompts_Activacion/2026-10-10_Prompt_Activacion_Boticario_Digital_101_v1_0.md` | 2781 | `a81bfd9ba3c9bbf31e843858d8dab2a93012f06f3dbf6180ab9853a1a8e9f873` | PASS |
| 7 | `00_CONTROL_MAESTRO/Spec_Driven_Development/2026-10-10_Auditoria_Triangulacion_y_Spec_Ficha_Saberes_FICHA_2_v0_1.md` | 16362 | `62e0e13a54e817f80375bfada7a3d65e129f1c1c837a652c59f91d949f0558bd` | PASS |
| 8 | `00_CONTROL_MAESTRO/Spec_Driven_Development/2026-10-10_Auditoria_Triangulacion_y_Spec_Ficha_Saberes_FICHA_2_v0_2.md` | 19960 | `8e877f816bf6916eaedcb6a2e28d20634053ee5870ced59cbf009eeb89912b6e` | PASS |
| 9 | `00_CONTROL_MAESTRO/Spec_Driven_Development/2026-10-10_Auditoria_Triangulacion_y_Spec_Ficha_Saberes_FICHA_2_v0_3.md` | 25572 | `ad9cbf1f0042ed88c3b89926e38429053dc465614ee8b78d4bb2e56f5a94a4ff` | PASS |
| 10 | `02_ARQUITECTURA_CONCEPTUAL/Arquitecturas_Referencia/2026-10-10_Documento_Fundacional_Ficha_de_Saberes_v1_0.md` | 14382 | `dbf6fce766f8669629a06b177a484328765dfefab4a84d8c3b6090a4e65c27c6` | PASS |
| 11 | `03_METODOLOGIA_Y_FLUJO_DE_TRABAJO/Ciclo_Vida_Proyectos/2026-10-09_Ficha_Activacion_Compacta_Boticario_Digital_101_v1_0.md` | 4525 | `ca13f47e7ba9939d0ef50d95ce6187c74dac707e9865a690e345ab75be7f3902` | PASS |
| 12 | `04_GOBERNANZA_ETICA_Y_RIESGOS/Registro_Excepciones/2026-10-09_Excepcion_Copia_Completa_Framework_V5_1_0_Boticario_v0_1.md` | 4654 | `d03a8f1dd8aa4544df84a474eef2e39e191fa7331306dfae2dd3f8a43fddfbf7` | PASS |
| 13 | `07_PLANTILLAS_Y_MODELOS/Plantillas_Documentos/2026-10-10_Plantilla_Ficha_de_Saberes_v0_3.md` | 12204 | `10c6d3dc26da8d36e4637f9c109722ac2a374b55541c2cff5301a07bd151014a` | PASS |
| 14 | `10_REPOSITORIOS_Y_FLUJO_TECNICO/CI_CD/Workflows_Framework_V5_1_0_Inactivos/README.md` | 954 | `7dfa9c4017a4c725fd87e5b9ac7e3e7fa0d941f005189581c00ba82b448f9e62` | PASS |
| 15 | `13_INVESTIGACION_Y_EVIDENCIA/Sintesis_Evidencia/2026-10-10_Ficha_Saberes_Petiveria_alliacea_Anamu_v0_1.md` | 21972 | `235aeda88eff2f7f885e932382882b426daa905f16da1b7598fbd12ede041734` | PASS |
| 16 | `15_EVALUACION_CALIDAD_Y_AUDITORIA/Evidencias_Validacion/2026-10-10_Informe_Validacion_FICHA_3_Anamu_v0_1.md` | 4963 | `0ae0efaec81e139f44c3d76cee98d9abc262b4ee93fd8aa88aabcd30bc40843f` | PASS |
| 17 | `18_DOCUMENTACION_ACTIVA/Changelog/2026-10-10_Changelog_Boticario_Prototipo_Framework_Ficha_Saberes_v1_0.md` | 2987 | `4624e1a015c492c82503dd791b02f117023fd692da04f499d18388db8a0ebd4f` | PASS |
| 18 | `18_DOCUMENTACION_ACTIVA/Cierres_Reportes/Bitacoras/2026-10-10_Bitacora_Sesion_Ficha_Saberes_Plano_Buen_Vivir_Framework_V5_1_v1_0.md` | 6053 | `4b424987ca5872bd42f5929c1056118303227701ccdbdcab25015afb04bb0e24` | PASS |
| 19 | `18_DOCUMENTACION_ACTIVA/Cierres_Reportes/Cierres_Sesion/2026-10-10_Cierre_Sesion_Boticario_v1_0.md` | 6803 | `d79bccab81f9b919f25fc4c613f071c033cf519ba4cf773e0f16d603c859898a` | PASS |
| 20 | `18_DOCUMENTACION_ACTIVA/Cierres_Reportes/Compendios/2026-10-10_Compendio_Sesion_Ficha_Saberes_Boticario_v1_0.md` | 4662 | `bff6d3408a9434dec0b5869dc42901566c609f88ae358d6713ba9a41604e9e50` | PASS |
| 21 | `18_DOCUMENTACION_ACTIVA/Primers_Continuidad/2026-10-10_Primer_Continuidad_Donde_Estamos_Boticario_v1_0.md` | 6977 | `9a2fc577d5b73f8703dde8b5f76ebca7eef7f156cf02c09d033af73d714fbef9` | PASS |
| 22 | `18_DOCUMENTACION_ACTIVA/Prompts_Activacion/2026-10-09_Hoja_Activacion_INTEGRATE_Boticario_borrador_v0_1.md` | 2911 | `67f7579a9037137529c089f60acb64195d59316d3562df8c0070fb57d598fc11` | PASS |
| 23 | `18_DOCUMENTACION_ACTIVA/Prompts_de_Sesion/2026-10-10_Prompt_Sesion_FICHA_4_Decisiones_y_v1_0_v1_0.md` | 1705 | `afd5b02667709f8d62b5e5929174700ea14ca4560f6fb1076f5aceaba4d239d0` | PASS |
| 24 | `18_DOCUMENTACION_ACTIVA/Registro_Decisiones/2026-10-09_Registro_Maestro_Decisiones_Boticario_Digital_101_v1_0.md` | 22040 | `57a55d403b661e2b21f7f0f723475f629cc7f50fab1cd61a8f66bee8dac5cb39` | PASS |
| 25 | `18_DOCUMENTACION_ACTIVA/WIKI_SYNC/2026-10-10_WIKI_SYNC_Ficha_Saberes_v1_0.md` | 1748 | `fdf96224c904e44ee075b8fac6d7c1aea2c0d2c7a6cb30a6424554cd9d51692e` | PASS |
| 26 | `README.md` | 15647 | `6b63af74356fe9a2b3b708b23d4e0cb0a3fb7423679902d890c1b544fcf99737` | PASS |

## Reproducción independiente
Desde un clon del repositorio con el commit base disponible, ejecutar Python 3 desde la raíz. Se usa git show para recuperar bytes sin depender de conversiones de finales de línea del directorio de trabajo. No se requiere checkout ni modificación de archivos.

```python
import hashlib, json, subprocess
ref = "86fcfaffb4dbfbd4177a5c9f5cf8f039c4e693a7"
manifest = "00_CONTROL_MAESTRO/Manifiestos/2026-10-10_Manifest_Cierre_Sesion_Boticario_v1_0.json"
def blob(path):
    return subprocess.check_output(["git", "show", f"{ref}:{path}"])
products = json.loads(blob(manifest))["productos"]
assert len(products) == 26
failed = []
for item in products:
    raw = blob(item["ruta"])
    digest = hashlib.sha256(raw).hexdigest()
    ok = digest == item["sha256"] and len(raw) == item["bytes"]
    print("PASS" if ok else "FAIL", digest, len(raw), item["ruta"])
    if not ok:
        failed.append(item["ruta"])
print(f"{len(products)-len(failed)}/{len(products)} PASS")
raise SystemExit(bool(failed))
```

Este procedimiento alternativo se proporciona para reproducción por otro agente o humano; no fue ejecutado en esta sesión. La comprobación ejecutada fue JavaScript sobre los bytes recuperados.

## Límites y continuidad
La coincidencia demuestra integridad respecto del manifiesto fijado en Git, no autenticidad criptográfica de la autoría, firma digital ni exactitud científica. No valida importación de ZIP, pruebas de software, todos los archivos del Framework ni transferencia de retorno. El criterio de integridad documental de D-A33 se considera demostrado en este alcance; no se cambia canon, gates, código ni datos. Próximo paso: auditoría técnica y prueba de reproducción independiente, seguida de FICHA-4 y retorno interagencial.
