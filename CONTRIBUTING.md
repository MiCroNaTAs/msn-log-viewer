# Bidra til MSN Log Viewer 🤝

Takk for interessen i å bidra til MSN Log Viewer! Dette prosjektet er åpent for bidrag fra alle, uansett erfaring.

## 💡 Hvordan kan jeg bidra?

Det finnes mange måter å bidra på:

### 🐛 Rapporter bugs
Fant du en feil? Opprett en [issue](https://github.com/dittbrukernavn/msn-log-viewer/issues) med:
- Beskrivelse av problemet
- Steg for å reprodusere feilen
- Forventet oppførsel vs. faktisk oppførsel
- Screenshots hvis relevant
- Din Python-versjon og operativsystem

### ✨ Foreslå nye funksjoner
Har du en idé? Opprett en issue med tag "enhancement" og beskriv:
- Hva funksjonen skal gjøre
- Hvorfor det er nyttig
- Eventuelt hvordan det kan implementeres

### 📝 Forbedre dokumentasjon
- Fiks skrivefeil
- Legg til manglende informasjon
- Skriv tutorials eller guides
- Oversett til andre språk

### 💻 Bidra med kode
- Implementer nye funksjoner
- Fiks bugs
- Forbedre ytelse
- Refaktorer kode

## 🚀 Kom i gang

### 1. Fork og klon
```bash
# Fork på GitHub, deretter:
git clone https://github.com/dittbrukernavn/msn-log-viewer.git
cd msn-log-viewer
```

### 2. Opprett en branch
```bash
git checkout -b feature/min-nye-funksjon
# eller
git checkout -b fix/bug-beskrivelse
```

### 3. Gjør endringer
- Skriv kode
- Test grundig
- Følg kodestilen

### 4. Commit
```bash
git add .
git commit -m "Beskrivelse av endringen"
```

### 5. Push og opprett Pull Request
```bash
git push origin feature/min-nye-funksjon
```

Gå til GitHub og opprett en Pull Request.

## 📋 Kodestil

### Python
- Følg [PEP 8](https://pep8.org/)
- Bruk 4 spaces for innrykk
- Maksimal linjelengde: 100 tegn
- Bruk beskrivende variabelnavn

### Kommentarer
```python
# Godt: Forklarer HVORFOR
# Beregn gjennomsnitt fordi median ikke fungerer med tomme lister
avg = sum(values) / len(values)

# Mindre bra: Forklarer HVA (koden sier det allerede)
# Legg sammen verdiene og del på antall
avg = sum(values) / len(values)
```

### Funksjoner
```python
def parse_message(xml_element):
    """
    Parser en XML melding-node til en dictionary.
    
    Args:
        xml_element: ET.Element representerer en Message-node
        
    Returns:
        dict: Dictionary med 'sender', 'message', 'timestamp'
    """
    # implementasjon...
```

## 🧪 Testing

Før du lager en Pull Request:

1. **Test manuelt**: Kjør programmet og test funksjonen din
2. **Test med ulike filer**: Prøv både små og store logg-filer
3. **Test kanttilfeller**: Hva skjer med tomme filer? Feil format?
4. **Test på din plattform**: Windows, macOS eller Linux

## 📝 Commit-meldinger

Gode commit-meldinger hjelper andre å forstå endringene:

```bash
# Godt
git commit -m "Legg til søkefunksjon med regex-støtte"
git commit -m "Fix: Løs crash ved tom logg-fil"
git commit -m "Docs: Oppdater installasjonsinstruksjoner"

# Mindre bra
git commit -m "Fix"
git commit -m "Updates"
git commit -m "asdf"
```

### Format
```
Type: Kort beskrivelse (maks 50 tegn)

Lengre forklaring hvis nødvendig (wrap på 72 tegn).
Forklar HVA og HVORFOR, ikke hvordan (koden viser hvordan).

Fixes #123
```

**Typer**:
- `Feat`: Ny funksjon
- `Fix`: Bug-fix
- `Docs`: Dokumentasjon
- `Style`: Formatering (ingen kodeendring)
- `Refactor`: Omstrukturering (ingen funksjonalitetsendring)
- `Test`: Legge til tester
- `Chore`: Vedlikehold

## 🎯 Ideer til bidrag

### Enkle (good first issue)
- [ ] Legg til flere fargetemaer
- [ ] Forbedre feilmeldinger
- [ ] Legg til keyboard shortcuts
- [ ] Oversett UI til andre språk

### Middels
- [ ] Implementer mørk modus
- [ ] Legg til emoji-konvertering (`:)` → 😊)
- [ ] Dato-filter funksjonalitet
- [ ] Lag ikoner for applikasjonen

### Avansert
- [ ] Aktivitetsgrafer (matplotlib)
- [ ] PDF-eksport i tillegg til HTML
- [ ] Batch-konvertering av flere filer
- [ ] Støtte for andre chat-logger (AIM, ICQ, etc.)

## 🔍 Pull Request prosess

1. **Beskriv endringene**: Hva har du gjort og hvorfor?
2. **Link til issue**: Hvis relevant, bruk "Fixes #123"
3. **Screenshots**: Hvis UI-endringer, legg ved bilder
4. **Test-resultater**: Hvordan har du testet?
5. **Vent på review**: Maintainer vil se på koden
6. **Gjør endringer**: Hvis det kommer tilbakemeldinger
7. **Merge**: Når alt er klart, merges PR

## ❓ Spørsmål?

Usikker på noe? Spør gjerne!
- Opprett en [Discussion](https://github.com/dittbrukernavn/msn-log-viewer/discussions)
- Eller spør i en issue

## 📜 Code of Conduct

### Vår forpliktelse
Vi forplikter oss til å gjøre deltakelse i prosjektet til en trakasseringsfri opplevelse for alle.

### Våre standarder
**✅ Positivt miljø:**
- Vær vennlig og respektfull
- Respekter ulike synspunkter
- Gi og aksepter konstruktiv kritikk
- Fokuser på hva som er best for prosjektet

**❌ Uakseptabel oppførsel:**
- Trakassering eller diskriminerende språk
- Trolling eller fornærmende kommentarer
- Offentlig eller privat trakassering
- Annen uprofesjonell oppførsel

## 🙏 Anerkjennelse

Alle bidragsytere blir listet i [CONTRIBUTORS.md](CONTRIBUTORS.md)!

---

**Takk for at du bidrar til å gjøre MSN Log Viewer bedre!** ❤️
