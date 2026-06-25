# 🤖 JERVIS AI Assistant

A modular AI Assistant built with Python and Google’s Gemini API featuring conversational AI, persistent memory, and a scalable architecture for future voice, automation, and system control.

---

## 🚀 Features

### ✅ Current Features
* **🤖 AI Chat**: Powered by Google Gemini.
* **🧠 Conversation Memory**: Remembers context across turns.
* **💾 Persistent JSON Storage**: Stores history safely on disk.
* **⚙️ Modular Clean Architecture**: Decoupled modules for configuration, brain, memory, and coordination.
* **🛡️ Secure Environment**: Safe handling of keys.
* **📂 Config Management**: Fail-fast startup configuration.
* **❌ Graceful Error Handling**: Captures network and system errors without crashing.
* **💬 Interactive CLI Interface**: A clean interactive command-line interface.
* **🔄 Multi-turn Conversation Context**: Automatically appends and prunes recent conversation history (last 10 turns).
* **📦 Git Version Control**: Ready for deployment and repository sharing.

---

## 📁 Project Structure

```text
jervis-ai-assistant/
│
├── core/
│   ├── assistant.py
│   ├── brain.py
│   └── config.py
│
├── memory/
│   ├── history.json
│   └── memory_manager.py
│
├── modules/
│   ├── browser.py
│   ├── chat.py
│   └── system.py
│
├── utils/
│   └── helpers.py
│
├── .env
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

---

## 🏗️ Architecture

```text
             User
               │
               ▼
      JervisAssistant
         │        │
         ▼        ▼
      Brain    Memory
         │        │
         ▼        ▼
     Gemini API  history.json
```

---

## ⚙️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Nitinsingh34-eg/jervis-ai-assistant.git
   cd jervis-ai-assistant
   ```

2. **Create virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Create `.env`**:
   Add the following line to a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=YOUR_API_KEY
   ```

5. **Run**:
   ```bash
   python main.py
   ```

---

## 💬 Example

```text
Welcome to Jervis AI Assistant
You:
Hello
JERVIS:
Hello! How can I help you today?
You:
My name is Nitin.
JERVIS:
Nice to meet you, Nitin!
You:
What is my name?
JERVIS:
Your name is Nitin.
```

---

## 🛠️ Technologies Used

* Python 3.13
* Google Gemini API (`google-genai` SDK)
* JSON
* python-dotenv
* Git & GitHub

---

## 📈 Development Roadmap

### ✅ Version 1.0
* AI Chat
* Gemini Integration
* CLI

### ✅ Version 2.0
* Memory Manager
* Assistant Controller
* Persistent Conversation History

### 🚧 Version 3.0
* Voice Input (Speech-to-Text)
* Voice Output (Text-to-Speech)
* Wake Word Detection

### 🚧 Version 4.0
* Browser Automation
* Application Control
* File Management

### 🚧 Version 5.0
* Desktop GUI
* Plugins
* Smart Automation
* Long-term Memory

---

## 🔒 Security

* API keys are stored securely in `.env`
* `.env` is excluded from Git using `.gitignore`
* Sensitive credentials are never committed to the repository

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to fork the project and submit a pull request.

---

## 👨‍💻 Author

**Nitin Singh**
* B.Tech Computer Science Engineering (GLA University, Mathura)
* GitHub: [Nitinsingh34-eg](https://github.com/Nitinsingh34-eg)

---

## ⭐ Support

If you like this project, please:
* ⭐ Star the repository
* 🍴 Fork it
* 📢 Share it with others

---

## 📜 License

This project is licensed under the MIT License.

---

## 🚀 Project Status

* **Current Version**: v2.0
* **Status**: Actively Under Development
* **Next Milestone**: Voice AI (Speech-to-Text + Text-to-Speech)
