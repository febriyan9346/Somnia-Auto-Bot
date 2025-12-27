# Somnia Auto Bot 🤖

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub Stars](https://img.shields.io/github/stars/febriyan9346/Somnia-Auto-Bot?style=social)](https://github.com/febriyan9346/Somnia-Auto-Bot/stargazers)

Automated bot for Somnia Network Quest platform with daily GM check-in, stats tracking, and multi-account support.

🔗 **Register Here**: [https://quest.somnia.network/referrals/3E914EEF](https://quest.somnia.network/referrals/3E914EEF)

## ✨ Features

- 🔐 **Multi-Account Support** - Manage multiple wallets simultaneously
- 🎯 **Auto Daily GM** - Automatic daily check-in for streak and points
- 📊 **Stats Tracking** - Real-time rank, points, and quest monitoring
- 🌐 **Proxy Support** - Built-in proxy rotation for enhanced privacy
- ⏰ **24h Auto Cycle** - Automated daily cycles with countdown timer
- 🎨 **Colorful Interface** - Beautiful console output with status indicators
- 🔄 **Smart Retry Logic** - Automatic error handling and recovery

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Ethereum wallet private keys

## 🚀 Installation

1. **Clone the repository**
```bash
git clone https://github.com/febriyan9346/Somnia-Auto-Bot.git
cd Somnia-Auto-Bot
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Setup configuration files**

Create `accounts.txt` and add your private keys (one per line):
```
0xYourPrivateKey1
0xYourPrivateKey2
0xYourPrivateKey3
```

(Optional) Create `proxy.txt` for proxy support:
```
http://user:pass@host:port
http://host:port
socks5://user:pass@host:port
```

## 🎮 Usage

Run the bot:
```bash
python bot.py
```

Select mode:
- **Option 1**: Run with proxy (requires proxy.txt)
- **Option 2**: Run without proxy

The bot will automatically:
1. Login to all accounts
2. Retrieve current stats
3. Perform daily GM check-in
4. Wait 24 hours before next cycle

## 📁 Project Structure

```
Somnia-Auto-Bot/
├── bot.py              # Main bot script
├── accounts.txt        # Private keys (create this)
├── proxy.txt           # Proxy list (optional)
├── requirements.txt    # Python dependencies
├── README.md          # Documentation
└── LICENSE            # MIT License
```

## 📦 Dependencies

- `requests` - HTTP library
- `eth-account` - Ethereum account utilities
- `web3` - Web3 Python implementation
- `colorama` - Colored terminal output
- `pytz` - Timezone calculations

## 🔒 Security Notes

⚠️ **IMPORTANT SECURITY WARNINGS**:

- **NEVER** share your `accounts.txt` file
- **NEVER** commit private keys to GitHub
- Store private keys securely
- Use `.gitignore` to exclude sensitive files
- Consider using environment variables for production
- Run bot on secure, trusted systems only

## 📊 Output Example

```
SOMNIA AUTO BOT
By: FEBRIYAN
============================================================

[12:34:56] [INFO] Wallet: 0x1234...5678
[12:34:57] [SUCCESS] Login successful!
[12:34:58] [SUCCESS] Stats Retrieved!
[12:34:58] [INFO] Rank: 1234 | Points: 5000 | Final Points: 5500
[12:34:58] [INFO] Streak: 15 days | Booster: 2.5x | Quests: 10
[12:34:59] [SUCCESS] GM Check-in Success!
[12:34:59] [SUCCESS] Booster: 2.5x | Points: 5050 | Streak: 16 days
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## ⚖️ License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/febriyan9346/Somnia-Auto-Bot/issues)
- **Discussions**: [GitHub Discussions](https://github.com/febriyan9346/Somnia-Auto-Bot/discussions)

## 🌟 Acknowledgments

- Somnia Network team for the quest platform
- Python community for amazing libraries
- All contributors and users

## ⚠️ Disclaimer

This bot is for educational purposes only. Use at your own risk. The author is not responsible for any consequences of using this software. Always comply with the terms of service of the platforms you interact with.

---

Made with ❤️ by [FEBRIYAN](https://github.com/febriyan9346)

**Don't forget to ⭐ star this repository if you find it helpful!**