# Runtime-paritet – Nyhetsbevakaren 1.1.0

Gemensamt kärnflöde: bygg och kvalitetssäkra nyhetsprofil → kör nyhetsbevakning → erbjud återkommande bevakning.

| Runtime | Instruktion | Knowledge | Aktuell webbsökning/källöppning | Schemaläggning |
|---|---|---|---|---|
| Chat ZIP | assistant/instructions.md | knowledge/ | Krävs i värd | Markdown; Tasks endast om tillgängligt och godkänt |
| Claude Projects | project/instructions.md | project/knowledge/ | Krävs i värd | Markdown eller inline |
| Claude Skills | skills/nyhetsbevakaren/SKILL.md | Skill-referenser | Krävs i värd | Markdown eller inline |
| Claude Plugin | skills/nyhetsbevakaren/SKILL.md | Skill-referenser | Krävs i värd | Markdown eller inline |
| OpenCode | AGENTS.md | knowledge/ | Kräver konfigurerad webbförmåga | Markdown eller inline |
| OpenAI Plugin | skills/nyhetsbevakaren/SKILL.md | Skill-referenser | Krävs i värd | Markdown eller inline |

Strukturellt kontrolleras att samtliga sex ZIP-paket innehåller full canonical instruktion och sju exakt identiska Knowledge-referenser. Källprojektet innehåller dessutom KNOWLEDGE.md (index). Händelsebaserad deduplicering, aktualitet, urval, neutralitet och osäkerhet är gemensamma. Ingen modell får simulera aktuell nyhetsresearch utan webbtillgång. Custom GPT är historiskt (avaktiverat). Inga externa MCP-integrationer eller lokala runtime-skript krävs eller påstås ingå.

Källor: canonical instruktion, gpt-project.yaml samt scripts/validate_runtime_parity.py. Funktionell paritet, webbförmåga, filgenerering, Skill-import och Tasks är **inte verifierade i live-värdar**. Tidigare 1.0.0-provning är inte ett nytt 1.1.0-värdtest.
