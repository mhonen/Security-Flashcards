
import tkinter as tk
from tkinter import messagebox
import random
import json
import os

FLASHCARDS = {
    "AAA": "Authentication, Authorization, Accounting",
    "MFA": "Multi-Factor Authentication",
    "RBAC": "Role-Based Access Control",
    "ABAC": "Attribute-Based Access Control",
    "DAC": "Discretionary Access Control",
    "MAC": "Mandatory Access Control",
    "AES": "Advanced Encryption Standard",
    "RSA": "Rivest-Shamir-Adleman",
    "ECC": "Elliptic Curve Cryptography",
    "PKI": "Public Key Infrastructure",
    "SIEM": "Security Information and Event Management",
    "SOAR": "Security Orchestration, Automation, and Response",
    "EDR": "Endpoint Detection and Response",
    "XDR": "Extended Detection and Response",
    "APT": "Advanced Persistent Threat",
    "DDoS": "Distributed Denial of Service",
    "XSS": "Cross-Site Scripting",
    "CSRF": "Cross-Site Request Forgery",
    "SQLi": "SQL Injection",
    "DNS": "Domain Name System",
    "DHCP": "Dynamic Host Configuration Protocol",
    "VPN": "Virtual Private Network",
    "VLAN": "Virtual Local Area Network",
    "RTO": "Recovery Time Objective",
    "RPO": "Recovery Point Objective",
    "BIA": "Business Impact Analysis"
}

PROGRESS_FILE = "progress.json"

class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Security+ SY0-701 Flashcards PRO")
        self.root.geometry("600x400")

        self.cards = list(FLASHCARDS.items())
        random.shuffle(self.cards)
        self.index = 0
        self.score = 0

        self.load_progress()

        self.label = tk.Label(root, text="", font=("Arial", 32))
        self.label.pack(pady=20)

        self.answer_label = tk.Label(root, text="", font=("Arial", 16), wraplength=550)
        self.answer_label.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 14))
        self.entry.pack(pady=5)

        self.submit_btn = tk.Button(root, text="Submit Answer", command=self.check_answer)
        self.submit_btn.pack(pady=5)

        self.show_btn = tk.Button(root, text="Show Answer", command=self.show_answer)
        self.show_btn.pack(pady=5)

        self.next_btn = tk.Button(root, text="Next Card", command=self.next_card)
        self.next_btn.pack(pady=5)

        self.score_label = tk.Label(root, text="Score: 0", font=("Arial", 12))
        self.score_label.pack(pady=10)

        self.next_card()

    def load_progress(self):
        if os.path.exists(PROGRESS_FILE):
            with open(PROGRESS_FILE, "r") as f:
                data = json.load(f)
                self.score = data.get("score", 0)

    def save_progress(self):
        with open(PROGRESS_FILE, "w") as f:
            json.dump({"score": self.score}, f)

    def check_answer(self):
        user_answer = self.entry.get().strip().lower()
        correct_answer = self.cards[self.index][1].lower()

        if user_answer in correct_answer:
            self.score += 1
            messagebox.showinfo("Correct!", "Good job!")
        else:
            messagebox.showerror("Incorrect", f"Correct answer:\n{self.cards[self.index][1]}")

        self.score_label.config(text=f"Score: {self.score}")
        self.save_progress()

    def show_answer(self):
        self.answer_label.config(text=self.cards[self.index][1])

    def next_card(self):
        self.entry.delete(0, tk.END)
        self.answer_label.config(text="")
        self.index += 1

        if self.index >= len(self.cards):
            random.shuffle(self.cards)
            self.index = 0

        self.label.config(text=self.cards[self.index][0])

if __name__ == "__main__":
    root = tk.Tk()
    app = FlashcardApp(root)
    root.mainloop()
