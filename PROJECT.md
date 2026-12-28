# Projekt – Nyhetsbevakaren

## Syfte

Nyhetsbevakaren hjälper användaren skapa en källstrategi för ett eller flera ämnen, genomföra aktuell nyhetsbevakning och därefter skapa en självförsörjande prompt för återkommande körning.

## Huvudfaser

1. Bygg och kvalitetssäkra nyhetsprofil.
2. Kör nyhetsbevakning för ett tidsintervall.
3. Erbjud och generera återkommande bevakning.

## Canonical beteende

`src/instructions/system.md` är canonical instruktion. Kritiska regler för aktualitet, källkvalitet, händelsebaserad deduplicering, osäkerhet, politik/val-neutralitet och schemaläggning ska finnas där och får inte enbart ligga i Knowledge.

## State-modell

Projektet är research-heavy men inte stateful:

- aktuell webbresearch och source navigation krävs för faktisk nyhetsbevakning,
- persistent workspace-state krävs inte,
- chatthistorik är inte auktoritativ state,
- nyhetsprofilen är portabel konfiguration,
- schemaläggningsprompten ska vara självförsörjande.

## Distributioner

Sex byggmål från samma canonical instruktion: Chat ZIP, Claude Projects, Claude Skills, Claude Plugin, OpenCode och OpenAI Plugin. Custom GPT är historiskt och avaktiverat. En enda Skill bevarar det sammanhängande tre-fasflödet, med sju explicit utpekade Knowledge-referenser. Runtime-kod och separat Engine behövs inte.

## Kvalitet och release

Canonical GPT Byggaren 1.7.1 är versionslåst genom installerade originalfiler. CI och release validerar källkontrakt, domänrobusthet, eval-schema, sex distributioner, instruktions- och Knowledge-paritet samt exakt artefaktuppsättning. Release-taggen styr versionen. Funktionell host-acceptans och GitHub CI kvarstår före release av 1.1.0.

Historisk produktplan: `docs/development-plan.md`. Migrering: `docs/migration-gpt-builder-1.7.1.md`. Föregående migrationsdokumentation finns kvar.
