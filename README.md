# Santa Inc. – workshop om dataplattform

I denne workshopen bruker dere Databricks til å gjøre rådata om til svar til en kunde. Caset finner dere i `2_TASKS.md`.

**Dere trenger bare to filer: `1_load_data` og `2_TASKS.md`.** La `AGENTS.md` (regler for Genie) og mappen `data` være i fred. Ingenting dere gjør, endrer originalfilene på GitHub, så andre grupper blir ikke påvirket. Hvis noe går galt i workspacet deres, kan dere kjøre `1_load_data` på nytt for å få ferske kopier av rådataene.

## Kom i gang (ca. 10 minutter)

1. **Logg inn** i gruppens Databricks Free Edition-workspace.

2. **Hent dette repoet inn i Databricks.** Klikk **Workspace** i menyen til venstre, og så **Create → Git folder**. Lim inn URL-en til dette repoet og klikk **Create**.
   <!-- SCREENSHOT: images/01_create_git_folder.png – the Create Git folder dialog with the repo URL filled in -->

3. **Last inn dataene.** Åpne notebooken `1_load_data` i den nye mappen og klikk **Run all** øverst. Vent til den skriver **Ferdig!** (et par minutter).
   <!-- SCREENSHOT: images/02_load_data.png – the 1_load_data notebook with Run all highlighted and "Ferdig!" in the output -->

4. **Lag deres egen notebook.** Klikk **Create → Notebook** inne i mappen `santa-inc-workshop`. Notebooken må ligge *inne i* denne mappen, ellers følger ikke Genie reglene for workshopen.
   <!-- SCREENSHOT: images/03_create_notebook.png – Create → Notebook inside the santa-inc-workshop folder -->

5. **Åpne Genie** (se *Slik jobber dere med Genie* under), les caset deres i `2_TASKS.md`, og sett i gang.

Hvis noe ikke fungerer, spør en fasilitator. Ikke bruk mer enn fem minutter på å stå fast i oppsettet.

## Slik foregår dagen

Dere skal ta dataene gjennom fire steg. Tenk på det som et kjøkken:

| Steg | På kjøkkenet | Hva dere gjør | Hvorfor det er viktig |
| --- | --- | --- | --- |
| 1. Rå | Varene er levert, fortsatt i posene | Last inn hver fil i en tabell akkurat som den er, og se på den | Dere har alltid originalen, så dere kan starte på nytt hvis noe går galt |
| 2. Rens | Skyll, kutt og kast det som er råttent | Rett opp formater, fjern rader som går igjen, bestem hva dere gjør med manglende verdier, og få ID-er til å stemme overens | Dårlige data gir feil svar, uansett hvor fint dashboardet ser ut |
| 3. Klar | Lag retten | Koble sammen tabeller og regn ut tallene som svarer på kundens spørsmål | Én tabell som svarer på ett spørsmål, er lett å sjekke og lett å stole på |
| 4. Server | Anrett | Lag et dashboard og presenter anbefalingen deres | Kunden trenger et svar, ikke en tabell |

## Slik jobber dere med Genie

Genie er AI-assistenten som er bygget inn i Databricks. Dere åpner den fra Genie-panelet i notebooken.
<!-- SCREENSHOT: images/04_open_genie.png – a notebook with the Genie panel open and where to click to open it -->

Genie skriver og kjører koden. **Gruppen tar beslutningene.** Genie kommer ofte til å stoppe opp og be dere velge mellom alternativer. Det er med vilje.

- Be om ett steg om gangen. Limer dere inn hele oppgaven, får dere et svar dere ikke klarer å forklare i pitchen.
- Be Genie forklare med enkle ord hva den gjorde, når dere er usikre.
- Spørsmål som fungerer bra:
  - «Last inn de skannede brevene i en tabell og vis oss 10 rader.»
  - «Hva ser rart ut i denne tabellen?»
  - «Hvilke alternativer har vi for radene som går igjen?»
  - «Hvor finner vi tabellen du nettopp lagde?»

## Hvor finner dere ting

- **Rådataene:** Klikk **Catalog** i menyen til venstre, og så **workspace → santa → raw**.
  <!-- SCREENSHOT: images/05_raw_files.png – Catalog with workspace → santa → raw open, showing the folders and files -->
- **Tabeller Genie lager:** Også under **Catalog → workspace**, i det skjemaet Genie brukte (spør Genie hvis dere ikke finner det). Klikk på en tabell og åpne **Sample data** for å se hva den inneholder.
  <!-- SCREENSHOT: images/06_table_sample_data.png – a table in Catalog with the Sample data tab open -->
- **«Select compute»:** Hvis Databricks ber dere velge compute for å vise eksempeldata, velger dere det eneste alternativet som finnes.
  <!-- SCREENSHOT: images/07_select_compute.png – the select compute prompt with the available option -->
- **Dashboard:** Klikk **New → Dashboard** i menyen til venstre, legg til den ferdige tabellen deres, og be Genie lage grafene og kartet.
  <!-- SCREENSHOT: images/08_new_dashboard.png – a new dashboard with a table added and the Genie panel open -->
