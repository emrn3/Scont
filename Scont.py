import tkinter as tk
from tkinter import messagebox
import threading
import time
import random
import re
import customtkinter as ctk
from googleapiclient.discovery import build
from PIL import Image, ImageTk

# ================== AYARLAR ==================
YOUTUBE_API_KEY = "YOUTUBE_API_KEYINIZI_BURAYA_YAZIN" 
POLL_INTERVAL = 5
# ============================================
root = ctk.CTk()
root.iconbitmap("icon.ico")
root.title("SAhibinden Paneli")

# ============================================
youtube = None
listening = False
live_chat_id = None
next_page_token = None

messages = []
right_cards = []

# ================== YOUTUBE YARDIMCI ==================

def extract_video_id(url):
    patterns = [
        r"v=([A-Za-z0-9_-]{6,})",
        r"youtu\.be/([A-Za-z0-9_-]{6,})",
        r"youtube\.com/live/([A-Za-z0-9_-]{6,})"
    ]
    for p in patterns:
        m = re.search(p, url)
        if m: return m.group(1)
    return None

def get_live_chat_id(video_id):
    global youtube
    req = youtube.videos().list(part="liveStreamingDetails", id=video_id)
    res = req.execute()
    items = res.get("items", [])
    if not items: return None
    details = items[0].get("liveStreamingDetails", {})
    return details.get("activeLiveChatId")

def fetch_messages():
    global next_page_token, listening, live_chat_id
    while listening:
        try:
            if not live_chat_id:
                time.sleep(5)
                continue
            req = youtube.liveChatMessages().list(
                liveChatId=live_chat_id,
                part="snippet,authorDetails",
                pageToken=next_page_token
            )
            res = req.execute()
            next_page_token = res.get("nextPageToken")
            items = res.get("items", [])
            for item in items:
                snippet = item["snippet"]
                author = item["authorDetails"]["displayName"]
                msg_type = snippet["type"]
                if msg_type == "superChatEvent":
                    message = snippet["superChatDetails"].get("userComment", "")
                    amount = snippet["superChatDetails"]["amountDisplayString"]
                elif msg_type == "superStickerEvent":
                    message = "[Super Sticker]"
                    amount = snippet["superStickerDetails"]["amountDisplayString"]
                else: continue
                entry = (author, message, amount)
                if entry not in messages:
                    messages.append(entry)
                    root.after(0, lambda e=entry: add_to_listbox(e))
            time.sleep(POLL_INTERVAL)
        except Exception as e:
            print("Hata:", e)
            time.sleep(5)

# ================== UI YARDIMCI ==================

def create_avatar(parent, name, size=48):
    canvas = tk.Canvas(parent, width=size, height=size, highlightthickness=0, bg="white")
    canvas.pack(side="left", padx=8)
    r = size // 2
    canvas.create_oval(2, 2, size-2, size-2, fill="#1f6aa5", outline="")
    initial = name[:1].upper() if name else "?"
    canvas.create_text(r, r, text=initial, fill="white", font=("Arial", 16, "bold"))
    return canvas

def update_count_label():
    count_label.configure(text=f"Toplam Mesaj: {len(messages)}")

def add_to_right_panel(entry):
    author, message, amount = entry
    card = tk.Frame(right_list_inner, bg="white", bd=1, relief="solid")
    card.pack(fill="x", padx=8, pady=6)
    top_row = tk.Frame(card, bg="white")
    top_row.pack(fill="x", pady=4)
    create_avatar(top_row, author)
    name_amount = tk.Frame(top_row, bg="white")
    name_amount.pack(side="left", fill="x", expand=True)
    tk.Label(name_amount, text=author, bg="white", font=("Arial", 11, "bold"), anchor="w").pack(anchor="w")
    tk.Label(name_amount, text=amount, bg="white", fg="#1f6aa5", font=("Arial", 10, "bold"), anchor="w").pack(anchor="w")
    tk.Label(card, text=message, bg="white", wraplength=380, justify="left", anchor="w").pack(fill="x", padx=10, pady=6)
    right_cards.append(card)
    update_count_label()

def add_to_listbox(entry):
    add_to_right_panel(entry)

def go_to_main():
    login_frame.pack_forget()
    main_frame.pack(fill="both", expand=True)

def start_app():
    global youtube, listening, live_chat_id, next_page_token, messages
    url = url_entry.get().strip()
    if not url:
        messagebox.showerror("Hata", "Video URL gir!")
        return
    video_id = extract_video_id(url)
    if not video_id:
        messagebox.showerror("Hata", "Geçerli bir YouTube URL gir!")
        return
    try:
        youtube = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
        chat_id = get_live_chat_id(video_id)
        if not chat_id:
            messagebox.showerror("Hata", "Video canlı değil veya chat aktif değil!")
            return
        live_chat_id = chat_id
        messages.clear()
        for c in right_cards: c.destroy()
        right_cards.clear()
        selected_name_var.set("—")
        selected_amount_var.set("—")
        selected_message_var.set("")
        update_count_label()
        go_to_main()
        live_status_label.configure(text="🔴 SuperChat Dinleniyor...")
        listening = True
        next_page_token = None
        t = threading.Thread(target=fetch_messages, daemon=True)
        t.start()
    except Exception as e:
        messagebox.showerror("Hata", str(e))

def pick_random():
    if not messages:
        messagebox.showwarning("Uyarı", "Listede SuperChat yok!")
        return
    index = random.randrange(len(messages))
    selected = messages.pop(index)
    card = right_cards.pop(index)
    card.destroy()
    author, message, amount = selected
    selected_name_var.set(author)
    selected_amount_var.set(amount)
    selected_message_var.set(message)
    update_count_label()

# ================== TKINTER UI ==================
ctk.set_appearance_mode("light")
root = ctk.CTk()
root.title("SuperChat Paneli")
root.after(0, lambda: root.state("zoomed"))

# ---------- LOGIN FRAME ----------
login_frame = ctk.CTkFrame(root, fg_color="#f4f6f9")
login_frame.pack(fill="both", expand=True)

center_container = ctk.CTkFrame(login_frame, fg_color="transparent")
center_container.place(relx=0.5, rely=0.5, anchor="center")

ctk.CTkLabel(center_container, text="YouTube Video URL", font=("Arial", 24, "bold")).pack(pady=20)
url_entry = ctk.CTkEntry(center_container, width=450, height=45, corner_radius=10, placeholder_text="https://www.youtube.com/watch?v=...")
url_entry.pack(pady=10)

btn_baslat = ctk.CTkButton(center_container, text="🚀 Başlat", width=250, height=50, corner_radius=10, font=("Arial", 16, "bold"), fg_color="#1f6aa5", hover_color="#144870", command=start_app)
btn_baslat.pack(pady=10)


# ---------- MAIN FRAME ----------
main_frame = ctk.CTkFrame(root, fg_color="#265978")

header = ctk.CTkFrame(main_frame, fg_color="transparent")
header.pack(fill="x", pady=(0, 0))

try:
    my_image = ctk.CTkImage(light_image=Image.open("icon.png"), dark_image=Image.open("icon.png"), size=(120, 100))
    logo_label = ctk.CTkLabel(header, image=my_image, text="")
    logo_label.pack(pady=(20,0))
except:
    pass

live_status_label = ctk.CTkLabel(header, text="", font=("Arial", 14, "bold"), text_color="white")
live_status_label.pack(pady=(0, 0))

content = ctk.CTkFrame(main_frame, fg_color="transparent")
content.pack(fill="both", expand=True, padx=20, pady=(5,0))

content.columnconfigure(0, weight=1)
content.columnconfigure(1, weight=1)
content.rowconfigure(0, weight=1)

# Panelleri uzatmak için sticky="nsew" yaptık ve pady değerini düşürdük
left_panel = ctk.CTkFrame(content, fg_color="white", corner_radius=15)
left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10), pady=(1, 0))

ctk.CTkLabel(left_panel, text="Seçilen Kişi", font=("Arial", 28, "bold"), text_color="black").pack(pady=15)

selected_name_var = tk.StringVar(value="—")
selected_amount_var = tk.StringVar(value="—")
selected_message_var = tk.StringVar(value="")

ctk.CTkLabel(left_panel, textvariable=selected_name_var, font=("Arial", 18, "bold"), text_color="#1f6aa5").pack(pady=2)
ctk.CTkLabel(left_panel, textvariable=selected_amount_var, font=("Arial", 16), text_color="gray").pack(pady=2)

msg_box = tk.Text(left_panel, height=12, wrap="word", font=("Arial", 12), bg="#f9f9f9", bd=0)
msg_box.pack(padx=20, pady=15, fill="both", expand=True) # expand=True ile mesaj kutusu da uzar
msg_box.config(state="disabled")

def sync_message_box(*args):
    msg_box.config(state="normal")
    msg_box.delete("1.0", tk.END)
    msg_box.insert(tk.END, selected_message_var.get())
    msg_box.config(state="disabled")

selected_message_var.trace_add("write", sync_message_box)

btn_sec = ctk.CTkButton(left_panel, text="🎲 Seç", width=180, height=50, corner_radius=10, font=("Arial", 18, "bold"), fg_color="#1f6aa5", hover_color="#144870", command=pick_random)
btn_sec.pack(pady=20)

count_label = ctk.CTkLabel(left_panel, text="Toplam Mesaj: 0", font=("Arial", 13), text_color="black")
count_label.pack(side="bottom", pady=10)

# Sağ panel uzatıldı
right_panel = ctk.CTkFrame(content, fg_color="white", corner_radius=15)
right_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0), pady=(1, 0))

ctk.CTkLabel(right_panel, text="Super Chat", font=("Arial", 28, "bold"), text_color="black").pack(pady=15)

canvas = tk.Canvas(right_panel, bg="white", highlightthickness=0)
scrollbar = tk.Scrollbar(right_panel, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True, padx=5)

right_list_inner = tk.Frame(canvas, bg="white")
canvas.create_window((0, 0), window=right_list_inner, anchor="nw")

def on_frame_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))
    canvas.itemconfig(canvas.find_all()[0], width=canvas.winfo_width())

right_list_inner.bind("<Configure>", on_frame_configure)

root.mainloop()