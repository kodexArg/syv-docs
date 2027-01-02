# Changelog

## [Unreleased]
- group: hermanas-de-batalla
  priority: high
  changes:
    - feat(canon): hermanas-de-batalla — ficha nueva: todas iguales y siempre especialistas en guardia personal; obedecen al suboficial de su escuadra con límites que fijan ellas; las custodes son el único escalafón reconocible y, en la guardia de una plana mayor, solo responden a la Priora
    - docs(canon): enlazada desde inquisicion y sor-sofia

- group: origen-de-la-confederacion
  priority: high
  changes:
    - feat(canon): confederacion-argentina — sección «El origen»: de la alianza de 2060 a Videla III y el Pacto de Unión de 2161; enlazada desde cronologia, sinopsis y videla-iv
    - fix(canon): Mendoza firmó el pacto, aunque en los hechos entra y sale de él

- group: barrido-de-contradicciones
  priority: high
  changes:
    - fix(canon): la Confederación nace en 2161 — corregidas las menciones anteriores (anatema-mecanico, darsena, mendoza, san-luis, universidades, los-remanentes)
    - fix(canon): Miguel ya manejaba la Inquisición en 2089 (los-remanentes); la Madre Superiora dirige el Faro, bajo su autoridad
    - fix(canon): el puesto de Gobernador Militar nace en 2155 bajo Videla III
    - fix(canon): el mar es dominio pirata (darsena); Río Negro queda al sur de la frontera (los-rezagos)
    - fix(canon): prohibición de criptografía en Mendoza, 2089 (antes, 1989)

- group: miguel-y-estanislao-fechas
  priority: high
  changes:
    - fix(canon): Estanislao III es Papa desde 2170, a los 68 (antes, 2156)
    - fix(canon): Videla III entrega el poder en 2168 y en 2178 se lo supone vivo
    - fix(canon): Monseñor Miguel maneja la Inquisición desde muchísimo antes de 2150; en público, ni la fecha ni su edad real constan
    - feat(canon): dato secreto — Miguel llega a Dársena en 2080 para hacerse cargo de la Inquisición
    - fix(canon): el Arzobispo Miguel de Córdoba, de 2061, no fue Papa

- group: videla-iii-amigos
  priority: high
  changes:
    - feat(canon): Videla III gobierna de ~2090 a 2168, hasta los 96, y es amigo de Monseñor Miguel y del cardenal Estanislao Máquez, futuro Papa Estanislao III

- group: videla-i-casi-desconocido
  priority: high
  changes:
    - fix(canon): Videla I casi no se conoce; gobernó Córdoba de 2057 a 2061, y la República Autónoma la proclama un gobernador sin nombre
    - fix(canon): Videla II toma Córdoba en 2061 y pone la fuerza detrás del Anatema

- group: videla-iii-el-religioso
  priority: high
  changes:
    - feat(canon): la dinastía Videla, de I a IV — Videla III, el Religioso, forja la Confederación; Videla IV toma el poder en 2168 (antes, 2147)
    - fix(canon): cuatro generaciones, no cinco (cordoba, capital)
    - fix(canon): en 2178 la frontera de 2169 está en silencio hace años, salvo Bahía Blanca, en disputa y con sus propias reglas; el mar es dominio pirata; el Anatema es unánime de los dos lados

- group: zanja-de-alsina-2168
  priority: high
  changes:
    - feat(canon): hito `2168-la-zanja-de-alsina` — batalla por Bahía Blanca (final abierto, cuatro resultados) y frontera de 2169 definida por Videla IV; la guerra sigue
    - feat(canon): ficha `bahia-blanca` — cuna del Ejército del Sur, ciudad autárquica desde 2150, Milicias neutrales
    - fix(canon): ejercito-rojo, franja-de-alsina, confederacion-argentina, fuerzas-armadas, 2178-actualidad y cronologia — frontera de 2169 sobre la Zanja, sin paz firmada; Bahía Blanca deja de ser bastión rojo en 2178 y su dueño queda abierto
    - fix(personajes): videla-iv — define la frontera en 2169

- group: disable-markdown-vault-and-codebase-cmp
  priority: high
  changes:
    - chore(harness): deshabilitados `markdown-vault-mcp`/`markdown-vault-syv` y `codebase-cmp`/`codebase-memory*` en este repo
    - chore(harness): `.claude/settings.json` con `disabledMcpServers` + `disabledMcpjsonServers`; `.mcp.json` vacío; `.cursor/mcp.json` con las mismas keys en `disabled: true`
    - refactor(harness): `AGENTS.md` — corpus por filesystem; eliminado el preflight gate blocking del vault MCP

- group: narrative-cap-01-cursiva-corte
  priority: high
  changes:
    - fix(narrativa): cap-01-cursiva.md — cerrado el corte del patio («El patio es el mejor lugar, pero»)
    - fix(narrativa): cap-01-cursiva.md — tohalla→toalla; restaurado el par de fragmentos «Una placenta. Una colmena.»
    - fix(narrativa): wikilink de origen [[4_diegesis/relatos/cursiva]] → [[4_diegesis/relatos/block_de_notas/cursiva]]
    - chore(narrativa): eco de grafo en primera mención de Sofía y de la Santa Inquisición

- group: highlight-marks-pass
  priority: high
  commit: 56d320d
  changes:
    - feat(proyecto): traits g/h added to kodex-style-canon.md — voice characteristics distilled from highlight-marks approval
    - feat(tools): syv-highlight-marks enhancements — README and highlight.py updates for mark tier system

- group: narrative-cap-01-cursiva-polish
  priority: normal
  commit: 9409a72
  changes:
    - fix(narrativa): cap-01-cursiva.md — typos corrected (innaturales, ascensión, incrustados, atrás)
    - fix(narrativa): cap-01-cursiva.md — tense slips smoothed to narrative present
    - fix(narrativa): cap-01-cursiva.md — duplicated Faro-lighting paragraph consolidated
    - chore(narrativa): trailing whitespace stripped

- group: relato-archivista-refactor-frontmatter-cierre
  priority: critical
  commit: 55fdea9
  changes:
    - refactor(relatos): frontmatter canónico de los seis archivos de «El Caso del Archivista» — entidad/alcance/estado cerrados
    - refactor(relatos): las tres PRDs (el-caso-del-archivista-prd, cap-01-el-sabueso-prd, cap-02-el-archivista-prd) llevan entidad:guia, alcance:secreto, estado:borrador, aliases exhaustivos, wikilinks de relaciones y spoilers marcados
    - feat(relatos): cap-01-el-sabueso-prd con wikilink a [[4_diegesis/relatos/cursiva|Cursiva]] (punto de partida de la historia)
    - feat(relatos): cap-02-el-archivista-prd con wikilink a [[3_personajes/principales/pedro-de-los-santos|Hermano Archivista Pedro de los Santos]]; spoiler: «El Archivista asesinado fue el segundo»
    - refactor(relatos): los dos archivos de prosa (cap-01-el-sabueso.md, cap-02-el-archivista.md) llevan entidad:relato, H1 con título de capítulo, related apuntando a su PRD
    - refactor(relatos): hub el-caso-del-archivista.md — listado de capítulos con prosa + PRD lado a lado; PRD global agregado a frontmatter y «Material de trabajo»
    - docs(infraestructura): cierre de infraestructura de relatos — lista canónica lista para escribir prosa

- group: relato-archivista-arquitectura-prds-capitulos
  priority: high
  commit: bb2a42b
  changes:
    - feat(relatos): nuevo PRD global el-caso-del-archivista-prd.md — arquitectura agnóstica a capítulos, sequencia de eventos (día vacío de Sofía, carta de ayuda vs. misión santa, llegada de Damián por aire desde ojos de Sofía, aduana, El Faro)
    - feat(relatos): cap-01-el-sabueso-prd.md — PRD del capítulo 1, separado de la prosa (referencia al relato «Cursiva» como punto de partida de la historia)
    - feat(relatos): cap-02-el-archivista-prd.md — PRD del capítulo 2 (el caso comienza, 7º piso de Seguridad Nacional, la excusa de la historia del mundo)
    - feat(relatos): cap-02-el-archivista.md creado vacío — archivo de prosa para capítulo 2
    - refactor(relatos): cap-01-el-sabueso.md vaciado — prosa limpia, guía vive en -prd
    - refactor(relatos): hub el-caso-del-archivista.md — wikilink de capítulo 1 redirigido a cap-01-el-sabueso-prd

- group: relato-archivista-reestructurado-capitulos
  priority: high
  commit: b0d38b0
  changes:
    - feat(relatos): reestructuración de «El Caso del Archivista» — patrón hub/capítulos; creada carpeta 4_diegesis/relatos/el_caso_del_archivista/
    - feat(relatos): nuevo hub canónico 4_diegesis/relatos/el_caso_del_archivista/el-caso-del-archivista.md — mantiene slug original, aloja capítulos
    - feat(relatos): primer capítulo 4_diegesis/relatos/el_caso_del_archivista/cap-01-el-sabueso.md — PRD desde POV de Sor Sofía, ambiance + escena principal (prosa pending)
    - feat(relatos): segunda escena 4_diegesis/relatos/el_caso_del_archivista/damian-el-sabueso.md — Damián Diconte en el rol de sabueso, backlinks consolidadas
    - refactor(archivo): movido borrador anterior → 4_diegesis/relatos/block_de_notas/el-caso-del-archivista-borrador.md (frontmatter retitulado; prosa preservada; estado borrador)
    - fix(personajes): repuntadas wikilinks en 3_personajes/principales/damian-diconte.md — (4 referencias) apuntadas al hub canónico
    - fix(deuda-tecnica): repuntadas wikilinks en 0_proyecto/deuda-tecnica/09-seguridad-nacional-darsena-vs-dns.md — (2 referencias) al hub canónico
    - fix(notas): repuntada wikilink en 4_diegesis/relatos/block_de_notas/el-caso-del-archivista-notas.md — (1 referencia) al hub canónico

- group: canon-meteorito-buenos-aires-2039
  priority: high
  commit: 3af3788
  changes:
    - feat(hitos): nuevo hito 2039-el-meteorito-de-buenos-aires.md — impacto canónico 4-abr-2039, cuerpo hielo puro ~50m, ~1 Megatón, cráter 800m, sin radioactividad
    - fix(cronologia): fecha correcta del Meteorito — 4-abr-2039 (no 2030-12-27); causación y energía documentadas; 1M + 5M muertes indirectas
    - fix(hitos): 2039-la-larga-noche.md — alineado con fecha 2039; estado canon añadido; prefijo escr removido; sección Cuerpo de Hielo incorporada
    - fix(hitos): 2031-la-fragmentacion-de-argentina.md — causación corregida a Nodo Sur (no meteorito); wikilink a [[2039-el-meteorito-de-buenos-aires]] agregado; estado canon reordenado
    - fix(hitos): 2034-a-cielo-abierto.md — fecha 2034 corregida de 2031; estado canon agregado
    - fix(sinopsis): sección renombrada a "El Colapso y la Fragmentación (2030-2039)"; causación alineada
    - fix(atlas): darsena.md — Historia refactorizado — separados eventos Nodo Sur (2030) y Cuerpo de Hielo (2039)
    - fix(atlas): universidad-pontificia-america.md — fecha impacto corregida a 2039

- group: canon-caridad-divina-erradicada-las-manos-calladas
  priority: high
  changes:
    - feat(facciones-menores): nueva secta clandestina [[las-manos-calladas|Las Manos Calladas]] (las-manos-calladas) — ex-miembros de la disuelta Congregación de la Caridad Divina, unidos por vínculos personales, sin jerarquía ni registros
    - refactor(canon): erradicar la Congregación de la Caridad Divina de raíz — purga de rastros en sinopsis, iglesia, exorcistas, arpistas y credos (hermandades, shipibo-conibo, guarani)
    - refactor(personajes): reasignar María, sor-nikole, sor-catalina, padre-alejandro-soria, hermana-laura-castillo a [[las-manos-calladas|Las Manos Calladas]]; red de vínculos personales tejida; carlos-gimenez como satélite periférico
    - refactor(diegesis): repuntar carta-a-sor-sofia y cursiva a [[las-manos-calladas|Las Manos Calladas]] respetando la voz epistolar
    - chore(canon): cero wikilinks colgantes a Congregación de la Caridad Divina en syv-docs (queda solo la referencia de origen histórico en la ficha de [[las-manos-calladas|Las Manos Calladas]])

- group: personajes-maria-unificada
  priority: high
  changes:
    - refactor(personajes): unificar las dos Marías en una sola ficha canónica (slug madre-superiora-maria) — biografía reconciliada (Congregación → dirección del Faro), 5 aliases; eliminada hermana-superior-maria.md
    - fix(personajes): repuntar backlinks al slug canónico — sor-nikole, hermana-laura-castillo, monseñor-miguel
    - fix(facciones): repuntar congregacion-caridad-divina.md y exorcistas.md a madre-superiora-maria
    - fix(sinopsis): repuntar referencia de María al slug canónico
    - feat(personajes): nueva ficha de Lisa (3_personajes/secundarios/lisa.md), nadadora de las Tuberías; enlazada desde walter-relato.md

- group: canon-anatema-mecanico-fecha-unificada
  priority: high
  commit: 902f766
  changes:
    - fix(cronologia): unificar fecha del Anatema Mecánico — 13-mar-2061 (+24h del Gran Silencio, Córdoba); eliminar variante errónea (+5 meses, 15-ago)
    - fix(codex): corregir siglo — "Constitución de 2161" → "2061" en anatema-mecanico.md
    - fix(facciones-menores): actualizar fecha en los-remanentes.md al canon 13-mar-2061
    - fix(codex): sincronizar qia-inteligencias-artificiales-cuanticas.md con fecha de Anatema Mecánico
    - fix(sinopsis): refrescar línea temporal del prólogo — Anatema Mecánico ahora 13-mar-2061

- group: canon-shipibo-conibo-intramuros-extramuros
  priority: normal
  commit: 7261f8c
  changes:
    - refactor(credos): Shipibo-Conibo — población refactorizada intramuros (censables, ~450) vs extramuros (incalculable); patrón Umbanda adoptado
    - refactor(facciones-menores): shipibo-conibo.md alineado con distribución intramuros/extramuros

- group: personajes-maria-aliases-desambiguacion
  priority: normal
  commit: 4128fa6
  changes:
    - refactor(personajes): madre-superiora-maria.md — refinados aliases para desambiguar de Hermana Superior María (secundaria)

- group: personajes-secundarios-grafo-wikilinks
  priority: normal
  commit: affd67a
  changes:
    - feat(personajes): 27 secundarios huérfanos — enganchados al grafo con wikilinks
    - refactor(indice): secundarios.md — listado de los 27 reparados + descripción breve de rol

- group: walter-relato-renombrado-elevado
  priority: normal
  commit: b4ae1d8
  changes:
    - refactor(relatos): walter.md → walter-relato.md — basename único, diferenciación de personaje Walter
    - feat(relatos): walter-relato.md elevado a versión mejorada del relato

- group: mocs-relatos-cronicas-cartas-cierre
  priority: normal
  commit: d6f7da7
  changes:
    - refactor(mocs): relatos.md, cronicas.md, cartas.md — agregado title + description + tags #entidad/guia
    - docs(structure): cerrados MOCs con [continuará...] — estructuras listas para expansión

- group: strip-framework-consolidate-cities
  priority: high
  commit: cad02ec
  changes:
    - refactor(frontmatter): eliminar TODOS los campos de framework legacy (sidebar, order, hidden, slug) de 31 archivos — corpus framework-agnóstico puro
    - refactor(structure): fusionar 4 index.md de ciudades (dársena, mendoza, san-luis, fuerte-san-martin) — prosa intro → epígrafe en <ciudad>.md
    - refactor(structure): renombrar index.md raíz → inicio.md — evitar patrón index.md de framework
    - chore(tooling): nuevo _tools/strip_framework.py (ruamel-based, reusa patrón migrate_metadata.py)
    - test(validation): verificación post-migración — 0 campos framework, 0 huérfanos de contenido real, 0 title: Index

- group: finalize-metadata-migration
  priority: high
  commit: pending
  changes:
    - chore(tooling): eliminar check_tags.py / remove_tags.py (scripts pre-taxonomía, reemplazados por _tools/migrate_metadata.py)
    - docs(guias): actualizar guía-de-metadatos.md — documentar eliminación de scripts obsoletos y referencia al migrador determinístico

- group: deterministic-metadata-migration
  priority: high
  commit: b2d4c05
  changes:
    - refactor(frontmatter): migración determinística de metadatos — eliminar ~24 tags legacy (trasfondo, atlas, geografia, religion, trasfondo/codex/*), normalizar folder en 14 index files, preservar campos de sitio legacy
    - refactor(relations): convertir anatema-mecanico tag → wikilink en related
    - feat(tooling): _tools/migrate_metadata.py (migrador ruamel-based determinístico, dry-run default, --apply para escribir; preserva quotes/indent, re-emite solo frontmatter)
    - test(tooling): 20 passing tests — idempotencia, preservación de cuerpo, validación YAML

- group: obsidian-anchor-metadata-rewrite
  priority: high
  commit: bd7b739
  changes:
    - docs(guias): reescribir guía de metadatos para paradigma Obsidian — taxonomía cerrada y wikilinks
    - docs(guias): alinear 5 guías hermanas (personajes, facciones, manual, plantillas, index)
    - chore(frontmatter): normalizar YAML y preservar campos de sitio legacy (sidebar, order, hidden, slug)

- group: obsidian-migration-complete
  priority: high
  commit: 96be17d
  changes:
    - refactor(tags): migrar 158 .md — tags organizacionales → taxonomía cerrada (#entidad/, #alcance/, #estado/)
    - refactor(wikilinks): convertir 148 cross-refs legacy (../x.md, @path, display-names) → wikilinks en cuerpo y frontmatter
    - refactor(aliases): añadir aliases en toda entidad con nombre propio — proteger contra renombres
    - refactor(spoilers): reemplazar alerta-spoiler* (legacy) → campo spoilers + tag #alcance/secreto
    - feat(ubicaciones): crear 8 fichas-stub (#estado/propuesta) — cementerio-de-chacarita, torres-hidroponicas, academia-de-ciencias-de-darsena, bazar-del-muro, aduana-nacional, mercado-de-antigua-estacion, jardines-del-norte, basilica-de-san-pedro
    - feat(facciones): crear 8 fichas-stub (#estado/propuesta) — direccion-nacional-de-seguridad, rtu, seguridad-urbana, curatores, curia-romana, alto-clero, archivistas-y-cientificos-teologicos, sanidad
    - chore(validation): verificación adversarial (orch-critic) — 0 wikilinks colgados reales, YAML válido, correlación spoilers↔#alcance/secreto, 0 huérfanos reales
