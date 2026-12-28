# Migration – GPT Byggaren 1.7.1 / Nyhetsbevakaren 1.1.0

Källa: erland/gpt-nyhetsbevakaren, main, ebf444936f4b3c5aac9057579bb7ac532d8c84ef. 98 verifierade Git-blobbar. Ursprunglig version 1.0.0 och byggmodell 1.5.0.

## Sex migrationssteg

1. **Inventering:** genomförd, säker kopia och originalinventering i MIGRATION-REPORT.json.
2. **Projektmodell:** en Skill för alla tre sammanhängande faser. Ingen uppdelning; originalinstruktion och alla domänresurser behålls. Modern workspace/state-modell är icke-persistent. Custom GPT avaktiverat. Sex paketeringsmål; host-acceptans ännu ej verifierad.
3. **Motor:** originalmotorn 1.7.1, självtest och SHA-256-integritetskontroll. Installerade originalfiler versionslåser bygget i källprojektet. Ingen projektspecifik Engine eftersom inga lokala runtime-skript krävs.
4. **Distributioner:** Chat, Claude Projects, Claude Skills, Claude Plugin, OpenCode, OpenAI Plugin plus källprojekt. Kontrollera full instruktion och sju domänreferenser i varje. Produktnamn utan gpt-prefix.
5. **Dokumentation/hygien:** README, PROJECT, STATUS, utvecklingsplan, runtime-paritet och status uppdaterade. Tidigare migrations- och releaserapporter kvar som historik. Äldre bygg-, lint-, hygiene- och distributionsskript ersatta på samma sökväg av originalmotor. Projektspecifika platform-, robustness-, asset-, parity- och readiness-validatorer anpassade, eval-validator bevarad. Alla tidigare spårade filer kvar; inga domänfiler borttagna.
6. **Slutverifiering:** lokala strukturella gates körda; GitHub CI och funktionell host-acceptans kvarstår. 33 instruction-eval- och 8 E2E-definitioner schema-validerade, inte nya språkmodellskörningar.

## Nästa steg

Överför källprojektet till granskbar PR, verifiera CI inklusive releasekedjans lokala motsvarighet, provkör aktuella värdar (webb, källöppning, filutdata, eventuell Tasks) och skapa därefter tagg v1.1.0. OpenCode kräver särskild kontroll av den konfigurerade webbförmågan.
