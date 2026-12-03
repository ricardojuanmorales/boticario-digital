# Protocolo de custodia híbrida · Boticario Digital 101
Fecha: 2026-12-03 · v1.0 · D-A36 aprobada por la dirección humana. Aplicación situada del Framework V5.1; no modifica el canon maestro.

## Principios
Preservar originales sin editar, una fuente por función, referencias lógicas, activación proporcional y agencia humana. D-A34/D-A35: consulta investigativa pública no equivale a publicación educativa en la app ni licencia de reutilización. El repositorio es público, incluso las ramas. No subir material sensible, consentimientos, originales ni imágenes sin autorización correspondiente.

## Estructura
Archivo local institucional respaldado (ruta propuesta relativa, no creada remotamente):
```
Boticario_Digital_101_Custodia/
  especies/
    <id-especie>/
      <version-ficha>/
        original/
        imagenes/
        manifest.json
        README.md
```
Conservar PDF/DOCX fuente, recursos extraídos sin recomprimir, procedencia y hashes. Identificador científico provisional, minúsculas ASCII con guiones, hasta resolver D-A29. No crear 101 carpetas vacías. Versionar por recepción real; preservar versiones anteriores. El paquete Anamu_Custodia_Local.zip puede descomprimirse en especies/petiveria-alliacea/v0.2/ sin cambiar sus rutas internas. Custodio confirma copia y respaldo; no registrar rutas personales absolutas en GitHub.

Repositorio: Markdown de investigación en 13_INVESTIGACION_Y_EVIDENCIA/Sintesis_Evidencia/; manifiestos de procedencia en 13_INVESTIGACION_Y_EVIDENCIA/Fuentes/; protocolo en 04/Politicas_Gobernanza; plantilla en 07/Modelos_Datos; decisiones en 18/Registro_Decisiones. Reutilizar familias existentes. Recursos de ejecución futuros: assets/images/plantas/<id-especie>/, con manifest.json y derivados autorizados. Esta familia técnica se aprueba como diseño situado por D-A36; materializar solo al recibir autorización de imágenes, no ahora. No es macroárea nueva. Registrar su creación efectiva en mapa estructural cuando ocurra.

## Flujo por especie
1. Recibir originales y confirmar versión, coautoría, procedencia y derechos; no inferir licencia.
2. Copiar bytes originales al archivo local, calcular SHA-256, tamaño; extraer imágenes sin regeneración y registrar página, dimensiones, formato y hash.
3. Crear manifest y copia Markdown de investigación autorizada; declarar condensaciones y vacíos, enlazar manifest y registro editorial. Nunca publicar datos restringidos.
4. Verificar cada archivo contra manifest; registrar recepción, custodio, respaldo y resultado. Mantener dos copias adicionales cuando sea viable (estrategia 3-2-1: tres copias, dos medios, una externa segura). Probar restauración periódica; no confundir ZIP descargable con custodia confirmada.
5. Revisar imágenes: fidelidad botánica por especialista, autoría, licencia, consentimiento cuando aplique, texto alternativo y uso previsto. IA debe rotularse; no utilizar como evidencia diagnóstica. Estados: candidata, revisada, autorizada para repositorio, autorizada para aplicación, retirada. Autorizaciones de repositorio y app son independientes; registrar responsable, fecha y alcance. No presumirlas por D-A36.
6. Solo tras autorización, generar derivados optimizados sin sustituir originales (JPEG/WebP según necesidad), guardar hash propio y vínculo al hash fuente, dimensiones y texto alternativo. Integrar por referencia relativa; no desplegar ni modificar main sin autorización.
7. Revisar integridad en cierres y antes de transferencias; ante discrepancia aislar copia, restaurar respaldo verificado, registrar incidencia. Retiro no borra automáticamente historia Git pública: evaluar derechos antes de subir.

## Convenciones
PDF: YYYY-MM-DD_Ficha_Saberes_<Genero>_<especie>_<nombre>_v0_2.pdf. Imagen: <id>_ilustracion_01.jpeg; para otros tipos usar fotografia, herbario, etc. Derivado: <id>_ilustracion_01_web_v01.webp. No renombrar originales sin conservar nombre recibido en metadata. Manifest incluye id, versión, rutas relativas, bytes, SHA-256, origen, derechos, estado, aprobación y trazabilidad. Null significa pendiente, no autorizado. No exigir exactitud clínica a una verificación binaria.

## Primer caso
Anamú v0.2: PDF y siete JPEG extraídos; registro 13_INVESTIGACION_Y_EVIDENCIA/Fuentes/2026-12-03_Manifest_Custodia_Anamu_v0_2.json. Archivo local preparado en ZIP; recepción/ubicación permanente y respaldo no confirmados. Imágenes candidatas, no se suben ni se integran. Sábila y restantes especies pendientes de recepción. No se cierran G7/G8/G9.
