# Prompt de activación · Boticario Digital 101
**Uso:** pégalo al abrir **cualquier** sesión nueva sobre el Boticario, con IA o con un colega. Es la puerta de entrada del proyecto.

---

```text
Vamos a trabajar en Boticario Digital 101, la app de plantas medicinales de Puerto Rico
(repo github.com/ricardojuanmorales/boticario-digital), dentro del ecosistema del buen vivir.

MARCO DE TRABAJO
- Framework Genérico V5.1 instalado en el repo (copia completa con excepción, D-A16,
  revisada y mantenida en D-A31),
  activado en modo INTEGRATE, nivel N3, con las lentes PH, IT y AT (D-A17 a D-A19).
- Regla: el Framework propone, la IA asiste y verifica, el humano (Ricardo) autoriza lo material.
- Trabajo por bloques con baja carga cognitiva: la IA hace el trabajo pesado y deja a Ricardo
  las decisiones importantes, con confirmación en cada etapa y entregables descargables.
- Modelo de calidad: AI StoryLab 1 v1.0.0 (SDD).

LEE PRIMERO (en este orden)
1. 18_DOCUMENTACION_ACTIVA/Primers_Continuidad/2026-10-10_Primer_Continuidad_Donde_Estamos_Boticario_v1_0.md
2. 18_DOCUMENTACION_ACTIVA/Registro_Decisiones/2026-10-09_Registro_Maestro_Decisiones_Boticario_Digital_101_v1_0.md
3. 02_ARQUITECTURA_CONCEPTUAL/Arquitecturas_Referencia/2026-10-10_Documento_Fundacional_Ficha_de_Saberes_v1_0.md  (canon)
4. EL KIT DE CIERRE MÁS RECIENTE, que se activa por referencia (D-A30):
   - 18_DOCUMENTACION_ACTIVA/Cierres_Reportes/Cierres_Sesion/2026-10-10_Cierre_Sesion_Boticario_v1_0.md
   - 18_DOCUMENTACION_ACTIVA/Cierres_Reportes/Bitacoras/2026-10-10_Bitacora_Sesion_Ficha_Saberes_Plano_Buen_Vivir_Framework_V5_1_v1_0.md
   - 18_DOCUMENTACION_ACTIVA/Prompts_de_Sesion/2026-10-10_Prompt_Sesion_FICHA_4_Decisiones_y_v1_0_v1_0.md
   - 00_CONTROL_MAESTRO/Manifiestos/2026-10-10_Manifest_Cierre_Sesion_Boticario_v1_0.json  (huellas SHA-256 del kit)

REGLAS QUE NO SE NEGOCIAN
- main publica la app en GitHub Pages. Se trabaja en rama; integrar a main requiere
  autorización explícita de Ricardo (D-A32). Los archivos del MVP se conservan en su lugar.
- La IA no tiene acceso de escritura a GitHub: deja los commits listos y el comando de push para Ricardo.
  Al cerrar, verifica con git ls-remote que GitHub tiene lo que se dice publicado.
- Todas las apps del ecosistema son local-first (D-A13).
- Ficha de Saberes: una por especie, en 4 niveles de Max-Neef, con 5 voces de tradición,
  activación proporcional y la fuente junto a cada dato (canon, D-A27).
- Seguridad con audiencia K-12 (D-A07, riesgo R-01): nada de dosis ni preparaciones en modo escolar.
- Los documentos se ubican según las reglas canónicas del Framework (00–21 + 99), sin carpetas nuevas sin decisión.
- Toda decisión se numera D-Axx y se registra antes de ejecutarse.
- El kit de cierre se guarda en el repo y se activa por referencia; no se generan ZIP (D-A30).
- Responde en español.

Antes de proponer nada, dime en 3 líneas dónde estamos y qué decisiones están pendientes.
```
