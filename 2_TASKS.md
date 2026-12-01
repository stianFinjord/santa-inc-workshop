# Oppgaver

Julenissen og bedriften Santa Inc har god erfaring med å planlegge jul, men han begynner å gå lei av alt stresset og manuelt arbeid siste ukene mot julaften. En av rådgiverne hans har foreslått å utvikle en dataplattform for å automatisere flere av prosessene, samt å gi bedre innsikt for å kunne ta bedre avgjørelser. Han synes også AI er spennende og ønsker å forberede bedriften for å ta i bruk mer av dette. Santa Inc har bestemt seg for å bruke litt av budsjettet på KPMG og utvikling av en dataplattform, helst med Databricks.

**Dere er KPMG-teamet.** Hver gruppe velger ett case. Casene henger ikke sammen.

---

## Dataene dere har fått

Alle grupper får de samme filene, og en del av jobben er å velge hvilke dere trenger. Filene ligger i **Catalog → workspace → santa → raw** (se *Hvor finner dere ting* i README).

| Fil eller mappe | Hva den inneholder |
| --- | --- |
| `wishes/email/` | E-poster fra barn, én fil per dag |
| `wishes/letters/scanned_letters.csv` | Papirbrev som nissene har skannet |
| `toys.parquet` | Julenissens offisielle leketøysliste |
| `postcodes.csv` | Norske postnumre med sted, region og koordinater |
| `production/` | Leker laget per verksted per dag, én fil per uke |
| `workshops.csv` | Julenissens 10 verksteder |
| `warehouses.csv` | Julenissens 3 lagre i Norge |
| `candidate_cities.csv` | 5 mulige steder for et nytt lager |
| `elves.csv` | Alle nissene, eksportert fra HR-systemet |
| `shifts/` | Alle vakter fra stemplingssystemet, én fil per dag |
| `pay_rates.csv` | Hva en time nissearbeid koster |
| `satisfaction_survey.csv` | Nissenes kvartalsvise trivselsundersøkelse |
| `catchup/` | Ferdige tabeller for grupper som står fast |

Alle dataene er oppdiktet for denne workshopen. Personnumrene er falske og tilhører ingen.

## Dette skal dere levere

Sett av rundt 25 minutter på slutten til dashboardet og pitchen.

- **Ett dashboard med et kart** som svarer på forretningsspørsmålene i caset deres.
- **En pitch på 2 minutter til Julenissen:** Hva fant dere, hva bør Julenissen gjøre, og hvor sikre er dere?
- **Vær klare til å forklare tre beslutninger.** Fasilitatorene kommer til å spørre *hvorfor*:
  1. Hvilke filer brukte dere, og hvilke lot dere være?
  2. Hvordan renset dere dataene?
  3. Hva gjorde dere med personopplysninger?

---

## Case 1: Er vi i rute, eller bør vi lage andre leker?

> «I fjor gikk vi tom for de lekene barna ønsket seg mest. I dag er det 1. desember. Har vi nok av alle lekene innen 22. desember, eller bør vi endre hva verkstedene lager?» — Produksjonssjef, Santa Inc.
>
> «Hvert barn får én gave: den leken de ønsket seg mest.» — Julenissen

**Forretningsspørsmålene Julenissen vil ha svar på:**

1. Hvilke leker ønsker barna seg mest?
2. Hvilke leker har vi for lite av, og hvilke har vi for mye av?
3. Har vi nok av alle lekene innen 22. desember, med dagens tempo?
4. Hvor i Norge bor barna som ikke får ønsket sitt oppfylt?
5. Hvilket verksted bør bytte til hvilken leke for å tette gapet?

**Slik kommer dere dit:**

- **Steg 1: Bestem hvilke data dere skal bruke.** Dere trenger ikke alle filene.
- **Steg 2: Last inn dataene og se på dem.** Hvor mange e-poster, brev og produksjonsrader finnes det? Ser noe feil ut?
- **Steg 3: Slå sammen e-postene og brevene til én ønskeliste.** Barn staver ikke alltid leketøysnavnene slik de står på Julenissens liste.
- **Steg 4: Bestem hvilket ønske hvert barn får.**
- **Steg 5: Bestem om dere stoler på produksjonstallene.**
- **Steg 6: Bestem hvilke kolonner dere skal koble sammen.** Hvordan sammenligner dere det barna ønsket seg med det verkstedene har laget?
- **Steg 7: Lag et dashboard som svarer på forretningsspørsmålene.**

**Står dere fast etter steg 4?** Be Genie laste inn `catchup/wishes_clean.parquet`. Den har én rad per barn med det ønsket de vil ha mest.

---

## Case 2: Hvor bør Julenissen bygge det neste lageret?

> «Vi har lagre i Oslo, Bergen og Trondheim, og noen barn venter altfor lenge på gavene sine. Vi har råd til ett lager til. Hvor bør det ligge?» — Logistikksjef, Santa Inc.

**Forretningsspørsmålene Julenissen vil ha svar på:**

1. Hvor bor barna, og hvor ligger Julenissens lagre i dag?
2. Hvilke regioner er dårligst dekket i dag?
3. Hvor mange barn bor mer enn 300 km fra et lager?
4. Hvilken av de 5 kandidatbyene bør få det nye lageret, og hvor mye hjelper det?
5. Ville svaret deres blitt et annet hvis dere målte «dårligst dekket» på en annen måte?

**Slik kommer dere dit:**

- **Steg 1: Bestem hvilke data dere skal bruke.** Dere trenger ikke alle filene. Hvilke forteller hvor barna og lagrene er?
- **Steg 2: Last inn dataene og se på dem.** Hvor mange e-poster og brev finnes det? Ser noe feil ut?
- **Steg 3: Slå sammen e-postene og brevene til én liste over barn.**
- **Steg 4: Bestem hvilke kolonner dere skal koble sammen.** Hvordan kommer dere fra et barn til et sted på kartet? Og fra et lager til et sted på kartet?
- **Steg 5: Bestem hva dere gjør med barn dere ikke klarer å plassere.** Hvor mange er det, og hvorfor kan de ikke plasseres?
- **Steg 6: Regn ut avstanden fra hvert barn til nærmeste lager.** Vi har bare avstand i luftlinje, ikke kjøreavstand. Ha det i bakhodet når dere svarer.
- **Steg 7: Bestem hva «dårligst dekket» betyr.** For eksempel: flest barn langt unna, lengst gjennomsnittlig avstand eller flest kilometer totalt.
- **Steg 8: Lag et dashboard som svarer på forretningsspørsmålene.**

**Står dere fast etter steg 5?** Be Genie laste inn `catchup/wishes_clean.parquet`. Den har én rad per barn, med sted, så dere kan gå rett til steg 6.

---

## Case 3: Har nissene riktig bemanning før julerushet?

> «Noen verksteder har høyt sykefravær og enorme overtidsregninger. Ett verksted bruker fredagene på teambuilding og ser ut til å lage færre leker. Bør vi kutte kostnader, ansette flere eller leie inn flere konsulentnisser?» — HR-sjef, Santa Inc.

**Forretningsspørsmålene Julenissen vil ha svar på:**

1. Hvor mye sykefravær og overtid har hvert verksted?
2. Hvilket verksted lager flest leker per arbeidstime?
3. Hva koster det å lage én leke på hvert verksted?
4. Hva koster overtid, konsulentnisser og faste nisser per leke, og hva ville skjedd hvis et verksted byttet ut konsulentnisser med faste nisser?
5. Henger trivselen sammen med sykefravær eller produksjon?

**Slik kommer dere dit:**

- **Steg 1: Bestem hvilke data dere skal bruke.** Dere trenger ikke alle filene.
- **Steg 2: Last inn dataene og se på dem.** Hvor mange nisser og vakter finnes det? Ser noe feil ut?
- **Steg 3: Bestem hvilke kolonner dere skal koble sammen.** Hvordan kobler dere en vakt til riktig nisse og riktig verksted?
- **Steg 4: Bestem hva dere gjør med verdier som mangler eller ser rare ut.**
- **Steg 5: Regn ut tallene dere trenger per verksted.**
- **Steg 6: Lag et dashboard som svarer på forretningsspørsmålene.**

**Står dere fast etter steg 4?** Be Genie laste inn `catchup/shifts_clean.parquet`. Den har én rad per vakt, koblet til nissen, verkstedet og timeprisen, så dere kan gå rett til steg 5.
