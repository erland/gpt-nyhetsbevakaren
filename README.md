# Nyhetsbevakaren

GPT för ämnesbaserad nyhetsbevakning: bygg en nyhetsprofil, kör aktuell källkritisk bevakning och skapa en portabel schemaläggningsprompt.

## Version och byggmål

Stabil produktreferens: 1.0.0. Migrerad källversion: 1.1.0 med canonical GPT Byggaren 1.7.1. Sex likvärdiga byggmål (värdmiljöparitet ska provköras):

- ChatGPT Chat (Chat ZIP)
- Claude Projects
- Claude Skills
- Claude Plugin
- OpenCode
- OpenAI Plugin

Custom GPT är historiskt och avaktiverat. Inget separat projektspecifikt Engine-paket behövs; byggmotorn ingår versionslåst i källprojektet, inte i runtimes.

## Canonical modell

- Instruktion: `src/instructions/system.md`
- Knowledge: `knowledge/`
- Eval-manifest: `evals/test-manifest.yaml`
- Projektkontrakt: `gpt-project.yaml`
- Runtime-paritet: `docs/runtime-parity.md`
- Status: `project-status.yaml` och `migration-status.yaml`
- Migrationsplan: `docs/migration-gpt-builder-1.7.1.md`

Aktuell webbsökning och källöppning krävs. Schemaläggning via Tasks är valfri, och portabel Markdown-prompt finns som fallback. Chatthistorik är inte auktoritativ persistent state.

## Bygg och verifiera

Med Python 3.12 och `pip install pyyaml jsonschema`:

```bash
export PYTHONDONTWRITEBYTECODE=1
python scripts/lint_gpt_project.py --project-root .
python scripts/project_hygiene.py --project-root . --mode checkpoint
python scripts/build_distributions.py --project-root . --version 1.1.0
python scripts/validate_release_readiness.py --version 1.1.0
```

GitHub Actions kör samma kontroller. Release-taggen styr versionsnumret; sju ZIP-filer (källprojekt + sex distributionsmål), SHA256SUMS.txt och DELIVERY-MANIFEST.json publiceras efter verifiering. Lokalt byggresultat är inte en bekräftad publicering eller ett funktionellt värdmiljötest.
