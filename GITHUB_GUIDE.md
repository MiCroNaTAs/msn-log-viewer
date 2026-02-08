# 🚀 Guide: Publiser MSN Log Viewer på GitHub

## Steg 1: Forbered lokale filer

### 1.1 Opprett en prosjekt-mappe
```bash
mkdir msn-log-viewer
cd msn-log-viewer
```

### 1.2 Kopier filene dine
Flytt disse filene til mappen:
- `msn_log_viewer_enhanced.py` (hovedprogrammet)
- `msn_log_viewer_original.py` (original versjon)
- `README.md` (GitHub README)
- `LICENSE` (MIT-lisens)
- `.gitignore` (ignorerer unødvendige filer)

## Steg 2: Initialiser Git lokalt

### 2.1 Åpne terminal i prosjekt-mappen
```bash
cd msn-log-viewer
```

### 2.2 Initialiser Git repository
```bash
git init
```

### 2.3 Legg til filene
```bash
git add .
```

### 2.4 Lag første commit
```bash
git commit -m "Initial commit: MSN Log Viewer v2.0"
```

## Steg 3: Opprett repository på GitHub

### 3.1 Gå til GitHub
1. Logg inn på [github.com](https://github.com)
2. Klikk på **"+"** i øvre høyre hjørne
3. Velg **"New repository"**

### 3.2 Fyll ut repository-informasjon
- **Repository name**: `msn-log-viewer`
- **Description**: "En moderne desktop-applikasjon for å lese MSN Messenger logger"
- **Public** eller **Private**: Velg Public for å dele med andre
- **IKKE** huk av for "Add a README file" (vi har allerede en)
- **IKKE** huk av for "Add .gitignore" (vi har allerede en)
- Klikk **"Create repository"**

## Steg 4: Koble lokal Git til GitHub

### 4.1 Kopier repository URL
GitHub viser deg kommandoer etter opprettelse. Kopier URL-en som ser slik ut:
```
https://github.com/dittbrukernavn/msn-log-viewer.git
```

### 4.2 Legg til remote
```bash
git remote add origin https://github.com/dittbrukernavn/msn-log-viewer.git
```

### 4.3 Bytt til main branch (hvis nødvendig)
```bash
git branch -M main
```

### 4.4 Push til GitHub
```bash
git push -u origin main
```

**Tips**: Første gang du pusher kan du bli bedt om å logge inn. Bruk GitHub username og et Personal Access Token (ikke passord).

## Steg 5: Sett opp Personal Access Token (hvis nødvendig)

Hvis du får feilmelding om autentisering:

### 5.1 Opprett token
1. Gå til GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Klikk "Generate new token (classic)"
3. Gi det et navn (f.eks. "msn-log-viewer")
4. Velg scope: `repo` (full control of private repositories)
5. Klikk "Generate token"
6. **KOPIER TOKEN NÅ** (du ser den aldri igjen!)

### 5.2 Bruk token som passord
Når du pusher, bruk:
- **Username**: ditt GitHub brukernavn
- **Password**: din Personal Access Token (ikke ditt vanlige passord)

## Steg 6: Forbedre repository-siden

### 6.1 Legg til Topics
1. Gå til ditt repository på GitHub
2. Klikk "⚙️ About" (øverst til høyre)
3. Legg til topics: `python`, `msn-messenger`, `tkinter`, `chat-viewer`, `nostalgia`

### 6.2 Legg til beskrivelse
I samme "About"-dialog:
- **Description**: "Desktop app for reading MSN Messenger logs with modern chat-style interface"
- **Website**: (hvis du har en)
- Huk av for "🎉 Releases" hvis du planlegger versjoner

### 6.3 Opprett en Release (valgfritt)
1. Gå til "Releases" (høyre sidebar)
2. Klikk "Create a new release"
3. Tag version: `v2.0.0`
4. Release title: `MSN Log Viewer v2.0 - Modern Edition`
5. Beskrivelse: List opp nye funksjoner
6. Last opp `.zip` med kode (GitHub gjør dette automatisk)

## Steg 7: Fremtidige oppdateringer

### 7.1 Gjør endringer lokalt
```bash
# Endre filene dine
# Test at alt fungerer
```

### 7.2 Commit endringene
```bash
git add .
git commit -m "Beskrivelse av endringene"
```

### 7.3 Push til GitHub
```bash
git push
```

## 📋 Nyttige Git-kommandoer

### Sjekk status
```bash
git status
```

### Se commit-historikk
```bash
git log
```

### Opprett ny branch
```bash
git checkout -b feature/ny-funksjon
```

### Bytt mellom branches
```bash
git checkout main
git checkout feature/ny-funksjon
```

### Merge branch til main
```bash
git checkout main
git merge feature/ny-funksjon
```

## 🎯 Tips for et profesjonelt repo

### 1. README.md
- ✅ Tydelig beskrivelse
- ✅ Screenshots/GIFs
- ✅ Installasjonsinstruksjoner
- ✅ Brukseksempler
- ✅ Lisens-informasjon

### 2. Issues og Discussions
- Aktiver "Issues" for bug-rapporter
- Aktiver "Discussions" for spørsmål fra brukere

### 3. GitHub Actions (avansert)
- Sett opp automatisk testing
- Automatisk release-bygging

### 4. Dokumentasjon
- Wiki for utvidet dokumentasjon
- CONTRIBUTING.md for bidragsytere

## ⚠️ Vanlige feil og løsninger

### Feil: "Permission denied (publickey)"
**Løsning**: Bruk HTTPS i stedet for SSH, eller sett opp SSH-nøkler.

### Feil: "Authentication failed"
**Løsning**: Bruk Personal Access Token i stedet for passord.

### Feil: "Updates were rejected"
**Løsning**: Pull endringer først: `git pull origin main`, deretter push.

### Feil: ".gitignore fungerer ikke"
**Løsning**: Fjern cached filer først:
```bash
git rm -r --cached .
git add .
git commit -m "Fix .gitignore"
```

## 📚 Lær mer

- [GitHub Docs](https://docs.github.com)
- [Git Documentation](https://git-scm.com/doc)
- [GitHub Desktop](https://desktop.github.com/) - GUI-alternativ til kommandolinje

## ✅ Sjekkliste

- [ ] Prosjekt-mappe opprettet
- [ ] Alle filer på plass
- [ ] Git initialisert lokalt
- [ ] Repository opprettet på GitHub
- [ ] Remote lagt til
- [ ] Første commit pushet
- [ ] README ser bra ut på GitHub
- [ ] Topics lagt til
- [ ] License valgt
- [ ] .gitignore fungerer

## 🎉 Gratulerer!

Prosjektet ditt er nå på GitHub! Del lenken med venner og familie. 

**Repository URL**: `https://github.com/dittbrukernavn/msn-log-viewer`

---

**Tips**: Hvis du vil, kan du legge til en "Star" ⭐ på ditt eget repo for å vise at du tror på det! 😊
