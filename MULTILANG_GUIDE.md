# 🌐 Flerspråklig MSN Log Viewer - Nye funksjoner

## Hva er nytt?

Din MSN Log Viewer støtter nå **både norsk og engelsk**! 

### 🎯 Hovedfunksjon: Språkvelger

- **Plassering**: Øverst til høyre i header (ved siden av knappene)
- **Språk**: 🇳🇴 Norsk eller 🇬🇧 English
- **Bytte språk**: Velg ønsket språk fra dropdown-menyen
- **Ingen omstart nødvendig**: Alt oppdateres øyeblikkelig!

## 📋 Hva oversettes?

Når du bytter språk, oppdateres automatisk:

### Brukergrensesnitt
- ✅ Alle knapper ("Åpne logg" / "Open Log")
- ✅ Søkefelt-label
- ✅ Filinformasjon
- ✅ Statistikk-tekster
- ✅ Vindu-tittel

### Dialogbokser
- ✅ Feilmeldinger
- ✅ Advarsler
- ✅ Bekreftelsesdialog ved HTML-eksport

### HTML-eksport
- ✅ Eksportert HTML-fil er på valgt språk
- ✅ Statistikk i HTML matcher valgt språk

## 🚀 Slik bruker du det

### 1. Start programmet
```bash
python msn_log_viewer_multilang.py
```

### 2. Bytt språk
1. Se øverst til høyre: "🌐 Språk:" / "🌐 Language:"
2. Klikk på dropdown-menyen
3. Velg "🇳🇴 Norsk" eller "🇬🇧 English"
4. Ferdig! ✨

### 3. Fortsett som normalt
- Last inn logg-filer
- Søk i meldinger
- Eksporter til HTML
- Alt fungerer på valgt språk!

## 💡 Tips

### For norske brukere
- Standard språk er norsk når du starter programmet
- Perfekt for å lese gamle MSN-logger fra norske venner

### For engelsktalende brukere
- Bytt til engelsk med ett klikk
- All funksjonalitet på engelsk
- HTML-eksport blir også på engelsk

### For flerspråklige miljøer
- Bytt språk når som helst
- Nyttig hvis du deler skjerm eller viser andre
- HTML-eksport tilpasses automatisk

## 🔧 Teknisk informasjon

### Arkitektur
```
LanguageManager
├── TRANSLATIONS dictionary
│   ├── 'no' (norsk)
│   └── 'en' (engelsk)
├── get(key) → henter oversettelse
└── set_language(lang) → bytter språk
```

### Legge til flere språk?

Programmet er bygget for lett utvidelse. Hvis du vil legge til flere språk:

1. Åpne `msn_log_viewer_multilang.py`
2. Finn `TRANSLATIONS` dictionary i `LanguageManager`
3. Legg til ny språkkode (f.eks. 'sv' for svensk)
4. Oversett alle nøkler til nytt språk
5. Oppdater dropdown i `create_widgets()`

### Eksempel - legge til svensk:
```python
'sv': {
    'title': "MSN Log Viewer - Nostalgi Edition",
    'open_log': "📂 Öppna logg",
    'export_html': "💾 Exportera HTML",
    # ... resten av oversettelsene
}
```

## 📦 Hvilken fil skal jeg bruke?

### For de fleste: `msn_log_viewer_multilang.py` ✅
- Flerspråklig støtte (norsk + engelsk)
- Alle funksjoner fra enhanced-versjonen
- Moderne design
- **ANBEFALT**

### Kun norsk: `msn_log_viewer_enhanced.py`
- Kun norsk språk
- Litt enklere kode
- Alle funksjoner bortsett fra språkvelger

### Enkel versjon: `msn_log_viewer_original.py`
- Din originale kode
- Tabell-basert visning
- Kun norsk

## 🌍 Språkstøtte-sammenligning

| Funksjon | Original | Enhanced | Multilang |
|----------|----------|----------|-----------|
| Norsk språk | ✅ | ✅ | ✅ |
| Engelsk språk | ❌ | ❌ | ✅ |
| Dynamisk bytte | ❌ | ❌ | ✅ |
| Chat-stil | ❌ | ✅ | ✅ |
| HTML-eksport | ❌ | ✅ | ✅ |
| Søkefunksjon | ❌ | ✅ | ✅ |
| Statistikk | ❌ | ✅ | ✅ |

## ❓ Vanlige spørsmål

**Q: Kan jeg bytte språk mens en fil er lastet?**  
A: Ja! Alt oppdateres automatisk, inkludert filinformasjon og statistikk.

**Q: Påvirker språkvalget HTML-eksporten?**  
A: Ja, HTML-filen eksporteres på det språket du har valgt.

**Q: Hva er standard språk?**  
A: Norsk er standard når du starter programmet.

**Q: Må jeg restarte programmet for å bytte språk?**  
A: Nei! Språket bytter øyeblikkelig uten omstart.

**Q: Støttes flere språk?**  
A: For øyeblikket norsk og engelsk. Men koden er bygget for lett utvidelse!

**Q: Fungerer søk på begge språk?**  
A: Ja, søkefunksjonen fungerer uavhengig av språkvalg.

## 🎉 Konklusjon

Den flerspråklige versjonen gir deg:
- ✅ Full fleksibilitet
- ✅ Internasjonal bruk
- ✅ Profesjonell presentasjon
- ✅ Alle funksjoner fra enhanced-versjonen

**Anbefaling**: Bruk `msn_log_viewer_multilang.py` for best opplevelse!

---

**God fornøyelse med nostalgien!** 🎊

*Whether you prefer Norwegian or English - we've got you covered!* 🌐
