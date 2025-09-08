```markdown
# 📸 Instagram Outreach System  

Automate Instagram outreach to potential clients or partners with customizable messaging, follower filters, and a modern PyQt5 GUI.  
This tool helps you **log in, search by hashtags, filter users by follower count, and send automated personalized messages** using the [instagrapi](https://github.com/adw0rd/instagrapi) library.  

🔗 **GitHub Repo:** [instagram-outreach-system](https://github.com/lokeegit/instagram-outreach-system.git)

---

## ✨ Features  

- 🔐 **Secure Login** — Login with your Instagram credentials via GUI.  
- 🏷 **Hashtag Targeting** — Search posts by a specific hashtag.  
- 👥 **Follower Filtering** — Only message users above a custom follower threshold.  
- 💬 **Message Templates** — Create, edit, and store multiple message templates. Supports `{name}` placeholder for dynamic personalization.  
- 📊 **Progress Tracking** — Visual progress bar and detailed activity log.  
- 🚦 **Rate Limit Handling** — Smart delays and error handling to avoid bans.  
- 🛑 **Stop Anytime** — Cancel automation mid-run with a single click.  

---

## 📂 Project Structure  

```

instagram-outreach-system/
│
├── main.py               # Main PyQt5 app with automation logic
├── requirements.txt      # Python dependencies
└── README.md             # Documentation (this file)

````

---

## ⚡ Installation  

1. **Clone the repository**  
```bash
git clone https://github.com/lokeegit/instagram-outreach-system.git
cd instagram-outreach-system
````

2. **Set up a virtual environment (recommended)**

```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the application:

```bash
python main.py
```

### Steps:

1. Enter your **Instagram username & password**.
2. Provide a **target hashtag** (e.g., `clothingbrand`).
3. Set the **minimum follower threshold** (e.g., `40,000`).
4. Choose the **number of messages** to send.
5. Edit or add **message templates**. Use `{name}` to personalize messages.
6. Click **Start Automation** and let the tool handle the rest! 🚀

---

## 📜 Example Message Templates

```text
Hey {name}, noticed your store and had a quick idea — I help brands like yours turn Instagram traffic into real e-commerce sales. Would love to show you how.
```

```text
Hi {name}, loved your page. Just wondering — do you have plans for an online store? I build slick e-commerce sites that convert.
```

---

## ⚠️ Disclaimer

This project is for **educational purposes only**.
Automating Instagram interactions can violate [Instagram’s Terms of Service](https://help.instagram.com/581066165581870).
Use responsibly and at your own risk.

---

## 💡 Future Enhancements

* [ ] Save/load templates from file
* [ ] Dashboard with analytics
* [ ] Multi-account support
* [ ] Cloud deployment option

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you’d like to improve.

---

## 📧 Author

👤 **Thirulokesh A**
🔗 [GitHub](https://github.com/lokeegit)

```
```
