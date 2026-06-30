# 🎥 YouTube Super Chat Picker

A desktop application that automatically monitors YouTube Live Super Chats and randomly selects a supporter for giveaways, rewards, or live events.

## 📖 About

**YouTube Super Chat Picker** is a Python desktop application built for livestream creators who want a simple and transparent way to select winners from Super Chat participants.

The application connects directly to the **YouTube Data API v3**, listens for incoming **Super Chats** and **Super Stickers**, and displays them in real time.

When it's time to pick a winner, simply press the **Random Pick** button. The application randomly selects one participant, removes them from the list to prevent duplicate winners, and displays:

* 👤 User name
* 💬 Super Chat message
* 💵 Donation amount

This makes giveaways during live streams fast, fair, and fully automated.

---

## ✨ Features

* 🔴 Real-time YouTube Live Chat monitoring
* 💬 Detects Super Chats and Super Stickers
* 👥 Displays all eligible participants
* 🎲 Random winner selection
* 🗑️ Automatically removes selected winners from the pool
* 💵 Displays donation amount
* 📝 Displays the original Super Chat message
* 📊 Live participant counter
* 🎨 Modern desktop interface built with CustomTkinter

---

## 🛠️ Technologies Used

* Python
* YouTube Data API v3
* CustomTkinter
* Tkinter
* Pillow (PIL)
* Google API Python Client

---

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/youtube-superchat-picker.git
cd youtube-superchat-picker
```

Install the required packages:

```bash
pip install customtkinter google-api-python-client pillow
```

Open the source code and replace:

```python
YOUTUBE_API_KEY = "YOUR_API_KEY"
```

with your own YouTube Data API v3 key.

Run the application:

```bash
python main.py
```

---

## 🎮 How to Use

1. Enter the URL of an active YouTube livestream.
2. Click **Start**.
3. The application begins listening for Super Chats and Super Stickers.
4. Every eligible participant is automatically added to the participant list.
5. Press **Random Pick** whenever you want to choose a winner.
6. The selected user's:

   * Name
   * Donation amount
   * Super Chat message

   are displayed on the left panel.

The selected participant is removed from the list, ensuring they cannot win twice.

---

## 📂 Project Structure

```
YouTube-SuperChat-Picker/
│
├── main.py
├── icon.png
├── icon.ico
├── requirements.txt
└── README.md
```

---

## 🚀 Future Improvements

* Export winner history
* Multiple winner selection
* Filter by minimum donation amount
* Ignore duplicate Super Chats from the same user
* OBS integration
* Winner animation and sound effects
* Automatic giveaway mode
* Support for YouTube Membership messages

---

## 📄 License

This project is licensed under the MIT License.

---

### Why This Project?

Livestream giveaways are often handled manually, making them slow and prone to mistakes. This application automates the entire process by collecting eligible Super Chat participants in real time and selecting winners randomly, ensuring a fast, transparent, and fair experience for both creators and viewers.
