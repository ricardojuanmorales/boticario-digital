# Registro Maestro de Decisiones — Boticario Digital 101

**Proyecto:** Boticario Digital 101 — ruta v1.0.0 bajo SDD
**Marco rector:** Framework Genérico **V5.1.0** (D-A14). El registro nació bajo V4.1.0; D-A05 y D-A06 se releyeron con V5.1 (D-A17, D-A18).
**Arquetipo de referencia:** AI StoryLab 1 v1.0.0
**Estado:** activo · v1.5 (2026-12-04), sucesor de v1.4; versiones anteriores preservadas.
**Nota de formato:** D-A06 queda reemplazada por D-A17 y D-A12 por D-A28. Las decisiones D-A01 a D-A32 se registraron en formato provisional. Se reescribirán en el formato canónico de §16.2 del Framework (once campos) al abrir el Bloque 4.

---

## Bloque 1 — Decisiones de apertura

### D-A01 · Repositorio de destino
**Fecha:** 2026-09-10
**Decisión:** La refactorización ocurre dentro del repositorio existente `github.com/ricardojuanmorales/boticario-digital`.
**Justificación:** preserva los 9 commits de historia, la URL de GitHub Pages ya publicada y los enlaces externos existentes.
**Consecuencias:** el MVP histórico se preserva por triple mecanismo — tag inmutable sobre `adbb520`, cartapacio `99_ARCHIVO_HISTORICO/MVP_2026_05/`, y ruta pública `/legado/` en Pages replicando el patrón `legacy-bridge` de AI StoryLab 1.

### D-A02 · Alcance de la v1.0
**Fecha:** 2026-09-10
**Decisión:** Ruta completa — catálogo auditado **más** capa de pedagogía lúdica: misiones, herbario personal y portafolio bajo decisión humana con export/import.
**Consecuencias:** requiere SPEC-OP de diseño instruccional, modelo conceptual de evidencia/portafolio y suites de prueba de ciclo creativo.

### D-A03 · Numeración de versiones
**Fecha:** 2026-09-10
**Decisión:** MVP se congela como `v0.9.0-mvp-historico`. La ruta SDD abre en `v0.4.0` y avanza hasta `v1.0.0` con los mismos nombres de fase que AI StoryLab 1.

### D-A04 · Ritmo de trabajo
**Fecha:** 2026-09-10
**Decisión:** Avance por bloques sin fecha fija. Cada bloque abre solo cuando el anterior cierra con decisión humana registrada.
**Consecuencias:** el cronograma del Bloque 3 se expresará en secuencia y criterios de cierre, no en fechas absolutas.

---

## Bloque 1.5 — Decisiones de activación (Framework §5, §6, §8)

### D-A05 · Nivel de activación
**Fecha:** 2026-09-10
**Decisión:** **N3 — Avanzado**, con ruta declarada a N4.
**Justificación:** se cumplen las siete reglas de §6.2 (perfiles transversales, Caleidoscopio, publicación, comunidad sensible, riesgos éticos y culturales, archivo y wiki, trazabilidad). Para N4 solo se cumplen 2 de 6 condiciones de §6.3.
**Consecuencias:** obliga a los nueve documentos mínimos de §14.1. Siete están ausentes hoy: brief, changelog, CHECKS, wiki, archivo ejecutado, primer de continuidad y manifest.

### D-A06 · Modo Caleidoscopio
**Fecha:** 2026-09-10
**Decisión:** **C4 base con C5 y C6 activados como modos concurrentes.**
**Reparto de gobierno:**
- C4 (tres perfiles) → arquitectura hexagonal y ciclo SDD
- C5 (pedagógico) → misiones, herbario, portafolio, evidencia del estudiante
- C6 (comunitario) → custodia, atribución comunitaria, licencia de datos, archivo vivo
**Justificación:** el Caleidoscopio es lógica integradora, no casilla excluyente. Declarar los tres evita que la custodia comunitaria entre tarde como deuda ética.

### D-A07 · Audiencia y alcance
**Fecha:** 2026-09-10
**Decisión:** La audiencia **incluye menores / K-12** y se **esperan colaboradores externos** vía PR.
**Consecuencias directas:**
- El JSON Schema de `plantas.json` deja de ser mejora y pasa a ser **contrato obligatorio con validación en CI** — sin él, un PR externo puede romper el catálogo o introducir contenido sanitario no verificado.
- Se activa gobernanza de contribución: revisión humana obligatoria de PRs que toquen datos de plantas, con atención especial a riesgo, contraindicaciones e interacciones.
- El herbario personal (D-A02) puede generar datos de menores. Privacidad por defecto pasa de principio a requisito verificable.
- **Abre R-01** (ver abajo).
**Nota:** no se confirmó adopción institucional formal por la UPR. N4 permanece como ruta, no como estado.

### D-A08 · Destinatario de la continuidad
**Fecha:** 2026-09-10
**Decisión:** El trabajo debe poder ser retomado por **un colega docente sin contexto previo**.
**Consecuencias:** el cartapacio `21_WIKI_DOCUMENTACION_HUMANA` deja de ser opcional. Exige guía docente, explicación del método en lenguaje humano y glosa de decisiones vigentes. Es también lo que hace el proyecto transferible como arquetipo a otros cursos.

---

## Bloque FICHA-1 — Ficha estandarizada (piloto: Anamú)

**Insumo:** `claude/FICHA-B1_Diagnostico_Anamu.md` · **Fecha:** 2026-10-09 · **Gates:** G5, G7, G9

### D-A09 · Dosis sin respaldo clínico
**Fecha:** 2026-10-09
**Decisión:** las dosis tradicionales se conservan, pero solo **rotuladas** como "reportada por tradición, no validada clínicamente", con su fuente y solo para la población adulta. En el modo escolar se ocultan.
**Consecuencias:** el esquema añade `dosis.estatus` (`validada_clinica` | `tradicional_reportada`) y `dosis.fuente`. La superficie escolar filtra por este campo. Es un insumo directo para cerrar **R-01**.

### D-A10 · Severidad de seguridad frente a evidencia
**Fecha:** 2026-10-09
**Decisión:** se conserva la severidad cautelosa del inventario y se añade un campo de **certeza** a cada contraindicación, interacción y efecto: `documentada` | `precautoria_por_falta_de_datos`.
**Consecuencias:** ninguna advertencia se debilita. Cada advertencia declara si se apoya en una fuente o en el principio de precaución.

### D-A11 · Imágenes generadas con IA
**Fecha:** 2026-10-09
**Decisión:** se aceptan ilustraciones generadas con IA en la galería.
**Consecuencias:** se mantiene obligatorio el rótulo "ilustración generada con [herramienta]; no sustituye la identificación botánica por ejemplar o especialista". El esquema añade `imagen.origen` (`foto` | `ilustracion_ia`) y `imagen.herramienta`. Queda pendiente decidir la licencia de esas imágenes cuando se resuelva D-08.

### D-A12 · Atribución de Guersom J. Báez Fonseca · **REEMPLAZADA por D-A28**
**Fecha:** 2026-10-09
**Decisión:** figura como **revisor/a** de la evidencia de la ficha de Anamú, en el módulo M9 (custodia y atribución).

---

## Bloque FICHA-1.5 — Aclaraciones del ecosistema (Plano del Buen Vivir)

**Insumo:** `claude/FICHA-B1.5_Plano_Conceptual_Buen_Vivir.md` · **Fecha:** 2026-10-09

### D-A13 · Local-first para todo el ecosistema
**Fecha:** 2026-10-09
**Decisión:** todas las aplicaciones del ecosistema serán local-first.
**Consecuencias:** Tablero tendrá que migrar su colaboración, que hoy depende de Google/Supabase y de un servidor. Refuerza D-A07: privacidad por defecto para audiencia K-12.

### D-A14 · Framework V5.1 embebido en cada repositorio
**Fecha:** 2026-10-09
**Decisión:** cada repositorio del ecosistema integra el Framework V5.1 dentro de sí, como lenguaje común y estructura de trabajo para una integración posterior.
**Consecuencias:** el Boticario es el primer prototipo de instalación, desde el zip del release estable v5.1.0. Las decisiones D-A05 y D-A06, tomadas con la V4.1, deben releerse con la V5.1.

### D-A15 · App del Framework como fuente de trabajo; portafolios interoperables
**Fecha:** 2026-10-09
**Decisión:** la fuente de trabajo es la app del Framework, adaptada por las personas usuarias. Cada repositorio ofrece un portafolio del tema, y los portafolios serán interoperables en una integración futura.
**Consecuencias:** el esquema `portfolio.schema.json` del Framework pasa a ser el candidato a contrato común entre repositorios. Reemplaza el "portafolio propio" previsto en D-A02 para el Boticario.

---

## Bloque FW-1/FW-2 — Prototipo e integración del Framework V5.1

**Insumos:** rama `prototipo/framework-v5.1.0` (commit `14534b9`), Ficha compacta de activación v0.1 y expediente Framework en borrador · **Fecha:** 2026-10-09

### D-A16 · Forma del Framework dentro del repositorio
**Fecha:** 2026-10-09
**Decisión:** **copia completa** del Framework V5.1.0 (release más los 3 documentos de fundamento del 8 de octubre), mezclada en la raíz, con **excepción registrada** en `04_GOBERNANZA_ETICA_Y_RIESGOS/Registro_Excepciones/2026-10-09_Excepcion_Copia_Completa_Framework_V5_1_0_Boticario_v0_1.md`.
**Justificación:** lenguaje común y estructura sólida para la integración posterior (D-A14).
**Consecuencias:**
- Exceptúa el antipatrón "copiar 00–21 dentro de cada proyecto" y la regla de materialización proporcional.
- El maestro sigue siendo la fuente canónica; las copias se declaran espejo físico.
- Se revisa al cerrar FICHA-2 o antes de fusionar a `main`. **Revisada el 2026-10-10: se mantiene (D-A31).**
- Es reversible a una capa mínima canónica en un solo commit.
- Abre un aprendizaje candidato para el maestro: qué significa "integrar dentro de sí".

### D-A17 · Relectura de D-A06 con la V5.1 (reemplaza a D-A06)
**Fecha:** 2026-10-09
**Decisión:** PH, IT y AT activos. Lo pedagógico (antes C5) y lo comunitario (antes C6) se conservan como focos de gobierno. El Caleidoscopio se registra como evento cuando el contraste entre lentes produzca algo nuevo (Candidato → Reconocido → Validado → Transferido).
**Justificación:** en V5.1 el Caleidoscopio es una propiedad emergente que se reconoce, no un modo que se declara. La intención de D-A06 se conserva.

### D-A18 · Niveles N1–N4 de la activación
**Fecha:** 2026-10-09
**Decisión:** proyecto N3 (D-A05) · producto esperado v1.0 N3, con ruta a N4 · autonomía N3.
**Justificación:** confirma D-A05 en el lenguaje de la V5.1, donde N1–N4 es madurez operacional situada y revisable: autonomía significativa con revisión humana en lo material.

### D-A19 · Activación INTEGRATE autorizada (Paso 4 cerrado)
**Fecha:** 2026-10-09
**Decisión:** se aprueban tal cual el modo INTEGRATE y las redacciones de la ficha compacta: problema, contexto, propósito, métodos, conocimiento, riesgos y gates.
**Consecuencias:**
- La activación se hizo en diálogo humano–IA, sin la app, como prevé el Contrato de Activación V5 §8 y §12.
- La app valida el expediente y lo reimporta sin pérdida.
- El expediente queda en el repositorio:
  - Paquete portable: `00_CONTROL_MAESTRO/Manifiestos/2026-10-09_Paquete_Proyecto_Framework_Boticario_Digital_101_v1_0.json` (y `.zip`, importable en la app).
  - Ficha autorizada: `03_METODOLOGIA_Y_FLUJO_DE_TRABAJO/Ciclo_Vida_Proyectos/2026-10-09_Ficha_Activacion_Compacta_Boticario_Digital_101_v1_0.md`.
  - Copia de este registro: `18_DOCUMENTACION_ACTIVA/Registro_Decisiones/`.
- La hoja de activación borrador (`18_DOCUMENTACION_ACTIVA/Prompts_Activacion/2026-10-09_Hoja_Activacion_INTEGRATE_Boticario_borrador_v0_1.md`) queda reemplazada por la ficha autorizada.
- **Siguiente bloque:** Plano del Buen Vivir · FICHA-2.

---

## Bloque FICHA-2 — Ficha de Saberes v0.2 (Plano del Buen Vivir)

**Insumo:** `00_CONTROL_MAESTRO/Spec_Driven_Development/2026-10-10_Auditoria_Triangulacion_y_Spec_Ficha_Saberes_FICHA_2_v0_2.md` · **Fecha:** 2026-10-10

### D-A20 · Una ficha única completa
**Decisión:** el Boticario, el Recetario y Yocahú usan la misma ficha, con todos sus módulos y sin perfiles por dominio.
**Consecuencias:**
- Ningún módulo se omite. Los vacíos declaran su estado: completo, parcial, no documentado (con fecha de búsqueda) o no aplica (con razón).
- Para publicar se exige un núcleo mínimo: T0, E1, E2, E3, E6, E7, N1, N2 y V1.
- La completitud se mide por módulo.

### D-A21 · Los cuatro niveles de Max-Neef como estructura
**Decisión:** la ficha completa se ordena en Empírico → Pragmático → Normativo → Valores. Las tarjetas de 15 s y 1 min son la puerta de entrada.

### D-A22 · Primer círculo de voces de tradición
**Decisión:** taína y afrocaribeña, Ayurveda, medicina tradicional china, andina y otras indígenas. La biomedicina entra por la evidencia T/E/H (E6).
**Consecuencias:** cada voz tiene su gramática y sus fuentes, y ninguna se traduce en otra (R3). Si una voz no tiene registro para la especie, el campo dice "no documentado"; nunca se rellena por analogía.

### D-A23 · Mapa de 13 dimensiones del bienestar
**Decisión:** el módulo V3 usa los 10 pilares del IBP más las dimensiones ambiental, económica y espiritual de las 8 dimensiones.
**Consecuencias:** V3 registra prácticas de buen vivir, no afirmaciones de salud. Abre una transferencia candidata hacia el Índice de Bienestar.

### D-A24 · Activación proporcional por especie (enmienda a D-A20)
**Fecha:** 2026-10-10
**Decisión:** esquema único, activación proporcional por especie y lente por repositorio.
- Cuatro clases de campo: obligatorio, condicional, opcional y durmiente.
- Cinco estados: activo completo, activo parcial, no documentado, no aplica y durmiente.
- El núcleo mínimo publicable se mantiene.
**Justificación:** prepara la base de conocimiento común futura, compartida entre repositorios, que cada uno interpreta desde su óptica. Los campos durmientes se conservan al compartir (regla I2: preservar lo desconocido).
**Consecuencias:**
- Las etiquetas `sistemas` del REPO pasan a ser disparadores de activación de voces.
- La spec sube a v0.3 (§4.7).

### D-A25 · Activación de módulos durmientes
**Fecha:** 2026-10-10
**Decisión:** las reglas proponen y el humano autoriza. Cada activación queda en el historial T0, con quién, cuándo y qué regla la propuso.

### D-A26 · Custodia por módulo
**Fecha:** 2026-10-10
**Decisión:** diferida. Se decide al integrar las bases entre repositorios.

### D-A28 · Rol de Guersom J. Báez Fonseca (reemplaza a D-A12)
**Fecha:** 2026-10-10
**Decisión:** Guersom J. Báez Fonseca es **coautor**.
**Justificación:** es coautor de la Ficha de Ingrediente Natural v3, la fuente principal del linaje de la Ficha de Saberes, y destinatario de la ficha actualizada del anamú.
**Consecuencias:** la ficha del anamú (FICHA-3) lleva la coautoría de Ricardo Juan Morales De Jesús y Guersom J. Báez Fonseca en T0. El documento fundacional lo registra en §10.
### D-A27 · Canonización del documento fundacional de la Ficha de Saberes
**Fecha:** 2026-10-10
**Decisión:** Ricardo aprueba los documentos de la ficha. El **Documento fundacional v1.0** pasa a **canon vigente** y se usa de ahora en adelante.
- Ubicación: `02_ARQUITECTURA_CONCEPTUAL/Arquitecturas_Referencia/2026-10-10_Documento_Fundacional_Ficha_de_Saberes_v1_0.md`.
- Se aprueban junto con él la Plantilla v0.3, la Spec FICHA-2 v0.3 y el primer de continuidad.
**Consecuencias:** el fundacional gobierna el propósito y los principios, y la spec gobierna la estructura. Cualquier cambio sigue sus reglas de evolución (§9).

### D-A29 · Identificador provisional de especie
**Fecha:** 2026-10-10
**Decisión:** mientras se define el formato definitivo, el identificador es el nombre científico aceptado en minúsculas con guion. Para el anamú: `petiveria-alliacea`.
**Consecuencias:** es provisional. El formato definitivo se decide antes del JSON Schema.

### D-A30 · Kit de cierre en el repositorio, activado por referencia
**Fecha:** 2026-10-10
**Decisión:** el kit de cierre de sesión **se guarda en el repositorio** y se **activa por referencia** desde el prompt de activación. **No se genera un ZIP** para subirlo después. Ricardo declara superado el §4 "Entrega estándar" del Protocolo de Cierre V4.1.1.
**Verificación:** en el Framework instalado no existe todavía un protocolo de cierre V5 escrito; el único es el de V4.1.1 (2026-05-28), que pide el ZIP. La decisión es coherente con la V5.1: el repositorio del proyecto es la fuente versionada de verdad (Arquitectura de distribución V5.1.0).
**Alcance:** no afecta el expediente portable (`00_CONTROL_MAESTRO/Manifiestos/..._Paquete_Proyecto_..._v1_1.zip`), que es el formato de importación de la app del Framework (Modelo Portable) y no un paquete de entrega.
**Consecuencias:**
- El prompt de activación lista las rutas del kit más reciente.
- El manifest conserva las huellas SHA-256 del kit.
- Se abre la transferencia candidata **T-004** al maestro: escribir el Protocolo de Cierre V5.
- El ZIP generado por error en esta sesión (`~/boticario-digital-101/Entregas_FICHA-3/2026-10-10_Paquete_Cierre_Sesion_Boticario.zip`) queda fuera del repositorio y puede borrarse.

### D-A31 · Revisión de la excepción D-A16: se mantiene la copia completa
**Fecha:** 2026-10-10
**Decisión:** se **mantiene** la copia completa del Framework V5.1.0. La revisión pendiente queda cerrada.
**Evidencia de la revisión** (preguntas del §5 de la excepción):
- ¿Se usó el lenguaje común del Framework? **Sí:** el trabajo del Boticario se ubicó en los cartapacios 00, 02, 03, 04, 07, 13, 15 y 18, y usó gates, niveles N1–N4 y lentes.
- ¿La copia generó confusión de identidad o de rutas? **Menor**, toda de la IA y corregida en la misma sesión (propuesta de prefijo `BD101_`, subcarpeta creada sin decisión).
- ¿Hubo divergencia con el maestro? **No:** ningún archivo del release se editó después de la instalación (`14534b9`).
**Consecuencias:** la copia completa entra a `main` con la integración (D-A32). La excepción sigue vigente y su aprendizaje candidato para el maestro se mantiene.

### D-A32 · Integración de la rama del prototipo en `main`
**Fecha:** 2026-10-10
**Decisión:** se integra `prototipo/framework-v5.1.0` en `main` ahora, **conservando los archivos del MVP en su lugar** para que la app publicada siga funcionando.
**Cómo se hizo:**
- Antes de fusionar se crea la etiqueta `v0.9.0-mvp-historico` sobre `adbb520` (D-A01, D-A03).
- Fusión `--no-ff`, para que la integración quede como un solo evento trazable.
- La rama solo cambia un archivo del MVP: `README.md`. `index.html`, `plantas.json` y los demás archivos de la app no cambian.
- Verificaciones previas: no hay workflows activos, ningún archivo pasa de 20 MB, y no hay sintaxis Liquid ni front matter inválido que rompa la publicación en GitHub Pages.
**Consecuencias:**
- `main` publica el Boticario en GitHub Pages y ahora contiene también el Framework y la Ficha de Saberes.
- El trabajo sigue en ramas; integrar a `main` requiere autorización explícita de Ricardo.
- Quedan pendientes de D-A01 la copia en `99_ARCHIVO_HISTORICO/MVP_2026_05/` y la ruta pública `/legado/`.

---

## Riesgos abiertos

### R-01 · Menores × contenido sanitario de alto riesgo · **CRÍTICO**
**Origen:** D-A07 + hallazgo de contenido del Bloque 1.
**Descripción:** el catálogo contiene 8 plantas de riesgo alto con contraindicaciones e interacciones medicamentosas de gravedad declarada, y 202 preparaciones con pasos ejecutables (infusión, decocción, tintura). Con audiencia K-12 confirmada, la aplicación puede entregar instrucciones de preparación a una persona menor de edad sin supervisión.
**Estado:** abierto, con avance parcial: D-A09 define el ocultamiento de dosis en modo escolar, y la ficha del anamú (FICHA-3) define 4 superficies por audiencia (N2), con mensaje escolar fijo y sin preparaciones ni dosis. Falta la política general en G7.
**Debe resolverse en:** G7 (ética y derechos), antes de cualquier trabajo de implementación de la capa pedagógica.
**Opciones a evaluar:** superficie diferenciada por audiencia; ocultar preparaciones de riesgo alto en modo escolar; requerir gesto explícito de adulto; o declarar el proyecto como consulta y no como guía de preparación para audiencias K-12.

---

## Hallazgos del Bloque 1 que originan spec o deuda

| ID | Hallazgo | Destino |
|---|---|---|
| D-05 | Superficie XSS: todo el contenido entra al DOM por `innerHTML` | G9 · bloqueante para v1.0 |
| D-04 | `plantas.json` sin JSON Schema | G5, G9 · **elevado a obligatorio por D-A07** |
| D-06 | Google Fonts y fotos de Wikimedia en tiempo de ejecución | G9 · rompe offline real |
| D-07 | Duplicación de fuentes canónicas (2 JSON, 2 HTML, copias fechadas) | G2 · acta de autoridad documental en apertura |
| D-08 | `LICENSE` ausente; datos de custodia sin licencia declarada | G7 · decisión constitucional de licencia dual |
| D-09 | Accesibilidad no verificada | G8 |
| D-11 | Sin capa i18n | G8, G11 |
| — | Campo `custodios`: obligaciones éticas hacia comunidades | G7 · gobernado por C6 |
| — | Riesgo de daño físico por contenido sanitario | G7 · auditoría `audit:safety` propuesta |
| F-01 | Referencias del catálogo sin revisión por pares (tiendas comerciales como fuente) | G5 · ficha estandarizada |
| F-02 | Afirmaciones sin fuente adyacente; ausencia de fecha de búsqueda | G5 · regla de oro de la ficha |

---

## Estado de los 14 Gates (§10)

| Gate | Estado | Bloqueante |
|---|---|---|
| G1 Propósito | 🟢 | |
| G2 Ubicación | 🟡 | |
| G3 Perfil / Caleidoscopio | 🟢 **cerrado por D-A17** (reemplaza a D-A06) | |
| G4 Metodología | 🟡 en curso (Bloques 2–3) | |
| G5 Evidencia | 🟡 Ficha de Saberes v0.3 aprobada y validada con el anamú (FICHA-3) | |
| G6 IA responsable | 🟡 | |
| G7 Ética y derechos | 🔴 | **Sí — R-01, custodia, licencia** |
| G8 Accesibilidad | 🔴 | |
| G9 Calidad | 🔴 | **Sí — XSS, schema, monolito** |
| G10 Documentación | 🟢 cierre de sesión completo (2026-10-10) | |
| G11 Wiki / transferencia | 🟡 documento fundacional, plantilla y primer humanos; wiki 21 pendiente (ver WIKI_SYNC) | |
| G12 Archivo | 🟡 etiqueta `v0.9.0-mvp-historico` creada (D-A32); copia en 99 y `/legado/` pendientes | |
| G13 Continuidad | 🟢 primer, prompts de activación y de sesión, y cierre (2026-10-10) | |
| G14 Estabilización | 🔴 destino de la ruta | |

---

*Registro abierto en el Bloque 1. Toda decisión posterior se numera D-Axx y se registra aquí antes de ejecutarse.*

**Pendientes al cierre del 2026-10-10:** autorizar la activación del anamú (D-A25) · aprendizajes A1–A6 · ¿ficha v1.0? · formato definitivo del identificador de especie · Protocolo de Cierre V5 (T-004).


---

## Reactivación 2026-12-01

### D-A33 · Continuidad interagencial Claude–ChatGPT
**Fecha:** 2026-12-01
**Estado:** aprobada explícitamente por la dirección humana en conversación de reactivación.
**Decisión:** reconocer la transición Claude–ChatGPT como experiencia experimental de continuidad interagencial mediada por el Framework Genérico V5.1.0, sin alterar la misión ni delegar autoridad humana.
**Justificación:** evaluar la reconstrucción del estado a partir de fuentes versionadas, sin depender de memoria privada del asistente.
**Consecuencias:** preservar decisiones, canon, historial y gates; registrar pérdidas, contradicciones e incertidumbres; evaluar retorno antes de declarar reversibilidad. Mantener INTEGRATE N3, PH/IT/AT, D-A30 y D-A32. No autoriza publicación del anamú, cambios de canon, fusión a main ni cierre de gates.
**Evidencia:** auditoría de reactivación sobre 86fcfaffb4dbfbd4177a5c9f5cf8f039c4e693a7; aprobación humana explícita. Véase [matriz de continuidad](../Cierres_Reportes/Reportes_Evaluacion/2026-12-01_Auditoria_Reactivacion_Continuidad_Interagencial_v0_1.md).
**Validación:** inicial y unidireccional; retorno, hashes y pruebas técnicas pendientes.


---

## FICHA-4 · 2026-12-03

La dirección humana aprobó el cierre de Fase 0 y la apertura de FICHA-4, una decisión por vez. El kit de cierre permanece en d30d737.

### D-A34 · Anamú: piloto activo y restringido
**Fecha:** 2026-12-03
**Estado:** aprobada por la dirección humana.
**Decisión:** activar la versión editorial v0.2 completada (15 de octubre de 2026, plantilla v0.3) como primer piloto de investigación y desarrollo. Publicación pública pendiente de decisión humana expresa. Segundo caso de verificación: sábila, anunciado pero pendiente de recepción y contraste. La Ficha Maestra y su prompt de activación anunciados se incorporarán tras recepción y comparación con el canon; objetivo: evolución de las candidatas a v1.0, no aprobación automática.
**Ejecución:** el PDF original se conserva fuera del repositorio público hasta disponer de custodia con acceso restringido o autorización explícita de acceso público al archivo. Una rama pública no es control de acceso. No se modifica main, aplicación, datos ni ficha histórica v0.1. No se atribuye validación clínica ni autorización de todos los módulos, licencias o consentimientos. Registro T0 editorial complementario en la nota de recepción; el original permanece intacto.
**Evidencia:** aprobación humana y recepción de PDF de 13 páginas, 1603093 bytes, SHA-256 768ba4d8078e54a2d85ba275ffff8b1fb0943be0bde4fff08ebd19f1125ec878. No se transfiere contenido del PDF al repositorio público. G7/G8/G9 abiertos.


### D-A35 · Consulta pública investigativa del piloto anamú
**Estado:** aprobada por dirección humana en conversación posterior a D-A34.
**Decisión:** levantar exclusivamente la restricción de acceso al Markdown del piloto anamú en el repositorio público, para investigación y desarrollo. Mantener pendiente la autorización de publicación como ficha de la aplicación. Actualizar README y ficha con advertencia explícita de no uso médico ni recomendaciones de salud. D-A34 permanece vigente en el resto de su alcance. PDF original no subido; licencia, consentimientos, validación científica y gates pendientes. No modificar main ni desplegar. Copia textual estructurada con condensaciones identificadas, no transcripción facsimilar.


### D-A36 · Custodia híbrida documental y gráfica
**Fecha:** 2026-12-03
**Estado:** aprobada por la dirección humana.
**Decisión:** originales en archivo local respaldado; Markdown autorizado y metadatos en GitHub; imágenes autorizadas en recursos locales de aplicación. Adoptar protocolo 04_GOBERNANZA_ETICA_Y_RIESGOS/Politicas_Gobernanza/2026-12-03_Protocolo_Custodia_Hibrida_Boticario_v1_0.md, plantilla 07_PLANTILLAS_Y_MODELOS/Modelos_Datos/Plantilla_Manifest_Custodia_Especie_v0_1.json, registro piloto 13_INVESTIGACION_Y_EVIDENCIA/Fuentes/2026-12-03_Manifest_Custodia_Anamu_v0_2.json. Aplicación proporcional a las 101 especies, sin carpetas vacías. No autoriza individualmente imágenes, publicación, licencias ni despliegue. Custodia permanente del paquete anamú pendiente de confirmación humana. Identificadores provisionales hasta D-A29. Main intacta.


### D-A37 · SAL-B y doble canal de sincronización
Fecha: 2026-12-04. Aprobada expresamente por dirección humana. Adoptar raíz ~/boticario-digital, repositorio/biblioteca/mediateca/.sincronizacion separados; ZIP incrementales, hashes y recibos, Git fast-forward sin push automático, caché independiente, actualización unificada y adenda de cierre. Evidencia: c433c14, CI 47343362378 y Terminal 0/0, 70/70, 30/30, 11 archivos instalados. Custodia anamú confirmada por salida local; respaldo pendiente. Protocolo 10_REPOSITORIOS_Y_FLUJO_TECNICO/CI_CD/2026-12-04_Protocolo_SAL_B_v1_0.md; adenda 00_CONTROL_MAESTRO/Protocolos_Cierre_Sesion/2026-12-04_Adenda_Cierre_Doble_Canal_Boticario_v1_0.md; informe 15_EVALUACION_CALIDAD_Y_AUDITORIA/Evidencias_Validacion/2026-12-04_Informe_Conciliacion_Historica_Boticario_v1_0.md. No autoriza main, despliegue, licencias, cambios al canon ni cierre de gates. Nuevo actualizador requiere prueba Mac. D-A33-C5 permanece candidato.
