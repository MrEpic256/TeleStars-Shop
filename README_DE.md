# Telegram Bot - Shop mit Telegram Stars

Ein Telegram-Bot zum Verkauf virtueller Gegenstände mit Telegram Stars (⭐).

![Bot Screenshot](image.png)

## Funktionen

### 🌍 Mehrsprachige Unterstützung
- 🇺🇦 Ukrainisch
- 🇷🇺 Russisch
- 🇬🇧 Englisch
- 🇩🇪 Deutsch

### 🔘 Benutzerfreundliche Schaltflächen
Der Bot verwendet praktische Reply-Keyboard-Schaltflächen am unteren Bildschirmrand - tippen Sie einfach auf die Schaltflächen, anstatt Befehle einzugeben!

### Für Benutzer
- 🛍️ **Artikel** - Verfügbare Artikel zum Kauf durchsuchen
- 💰 **Guthaben** - Sterneguthaben überprüfen
- 📜 **Verlauf** - Kaufhistorie anzeigen
- 🌍 **Sprache** - Oberflächensprache ändern

### Für Administratoren
- `/give_stars <user_id> <amount>` - Sterne zu einem Benutzer hinzufügen
- `/admin_stats` - Allgemeine Statistiken
- `/sales_analytics` - Detaillierte Verkaufsanalysen
- `/item_performance <item_id>` - Artikelstatistiken

### Für Eigentümer
- `/credit_stars_bulk <amount> <user_id1> <user_id2> ...` - Sterne zu mehreren Benutzern hinzufügen
- `/set_stars <user_id> <amount>` - Genaue Anzahl von Sternen festlegen

## Installation

1. Abhängigkeiten installieren:

```bash
pip install -r requirements.txt
```

2. `config.py` konfigurieren:
   - Fügen Sie Ihren Bot-Token zu `BOT_TOKEN` hinzu
   - Setzen Sie Ihre Telegram-ID in `OWNER_ID`
   - Fügen Sie Admin-IDs zu `ADMIN_IDS` hinzu

3. Bot starten:

```bash
python main.py
```

## Projektstruktur

```
├── main.py              # Einstiegspunkt
├── config.py            # Bot-Konfiguration
├── locales.py           # Mehrsprachige Unterstützung
├── handlers/            # Befehlshandler
│   ├── common.py        # Gemeinsame Befehle
│   ├── user.py          # Benutzerbefehle
│   └── admin.py         # Admin-Befehle
├── keyboards/           # Tastaturen
│   ├── inline.py        # Inline-Tastaturen
│   └── reply.py         # Reply-Tastaturen
├── models/              # Datenmodelle
│   ├── transaction.py   # Transaktionen
│   └── analytics.py     # Analysen
├── storage/             # Datenspeicherung
│   └── json_storage.py  # JSON-Speicher
└── data/                # Daten (automatisch erstellt)
```

## Technologien

- [Aiogram 3.x](https://docs.aiogram.dev/) - Asynchrones Framework für Telegram Bot API
- JSON - Datenspeicherung
- Telegram Stars - Zahlungssystem

## Warum dieser Bot?

- ✅ **Sofort einsatzbereit** - Einfach Bot-Token hinzufügen und starten
- 🌍 **Mehrsprachig** - Unterstützt 4 Sprachen von Anfang an
- 📊 **Analysen** - Verkäufe und Benutzerverhalten verfolgen
- 🎨 **Moderne Benutzeroberfläche** - Reply-Keyboard-Schaltflächen für einfache Navigation
- 💾 **Einfache Speicherung** - JSON-basiert, keine Datenbank erforderlich
- 🔒 **Admin-Panel** - Benutzer verwalten und Statistiken anzeigen

## Lizenz

MIT-Lizenz - siehe [LICENSE](LICENSE)-Datei für Details

---

🇬🇧 [English](README.md) | 🇩🇪 **Deutsch**
