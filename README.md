# Telegram Bot - Shop with Telegram Stars

A Telegram bot for selling virtual items using Telegram Stars (⭐).

![Bot Screenshot](image.png)

## Features

### 🌍 Multi-language Support
- 🇺🇦 Ukrainian
- 🇷🇺 Russian
- 🇬🇧 English
- 🇩🇪 German

### 🔘 User-Friendly Buttons
The bot uses convenient reply keyboard buttons at the bottom of the screen - just tap the buttons instead of typing commands!

### For Users
- 🛍️ **Items** - Browse available items for purchase
- 💰 **Balance** - Check your stars balance
- 📜 **History** - View purchase history
- 🌍 **Language** - Change interface language

### For Administrators
- `/give_stars <user_id> <amount>` - Add stars to a user
- `/admin_stats` - General statistics
- `/sales_analytics` - Detailed sales analytics
- `/item_performance <item_id>` - Item statistics

### For Owner
- `/credit_stars_bulk <amount> <user_id1> <user_id2> ...` - Add stars to multiple users
- `/set_stars <user_id> <amount>` - Set exact amount of stars

## Installation

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Configure `config.py`:
   - Add your bot token to `BOT_TOKEN`
   - Set your Telegram ID in `OWNER_ID`
   - Add admin IDs to `ADMIN_IDS`

3. Run the bot:

```bash
python main.py
```

## Project Structure

```
├── main.py              # Entry point
├── config.py            # Bot configuration
├── locales.py           # Multi-language support
├── handlers/            # Command handlers
│   ├── common.py        # Common commands
│   ├── user.py          # User commands
│   └── admin.py         # Admin commands
├── keyboards/           # Keyboards
│   ├── inline.py        # Inline keyboards
│   └── reply.py         # Reply keyboards
├── models/              # Data models
│   ├── transaction.py   # Transactions
│   └── analytics.py     # Analytics
├── storage/             # Data storage
│   └── json_storage.py  # JSON storage
└── data/                # Data (auto-created)
```

## Technologies

- [Aiogram 3.x](https://docs.aiogram.dev/) - Asynchronous framework for Telegram Bot API
- JSON - Data storage
- Telegram Stars - Payment system

## Why This Bot?

- ✅ **Ready to use** - Just add your bot token and run
- 🌍 **Multi-language** - Supports 4 languages out of the box
- 📊 **Analytics** - Track sales and user behavior
- 🎨 **Modern UI** - Reply keyboard buttons for easy navigation
- 💾 **Simple storage** - JSON-based, no database required
- 🔒 **Admin panel** - Manage users and view statistics

## License

MIT License - see [LICENSE](LICENSE) file for details

---

🇬🇧 **English** | 🇩🇪 [Deutsch](README_DE.md)