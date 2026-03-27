import tkinter as tk
import json

with open("questions.json", "r", encoding="utf-8") as f:
    QUESTIONS = json.load(f)

PROFILS = {
    "Tech":     "🖥️ Ingénieur logiciel / Data Scientist",
    "Créatif":  "🎨 Designer / Réalisateur / Auteur",
    "Humain":   "🩺 Médecin / Psychologue / Prof",
    "Ambition": "📈 Entrepreneur / Trader / Consultant"
}

VOTES = [
    ["Tech", "Créatif", "Ambition", "Humain"], 
    ["Ambition", "Créatif", "Tech", "Humain"],
    ["Tech", "Créatif", "Humain", "Ambition"],
    ["Tech", "Humain", "Créatif", "Ambition"],
    ["Tech", "Créatif", "Humain", "Ambition"],
]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quel métier est fait pour toi ?")
        self.root.geometry("600x400")
        self.root.resizable(False, False)

        self.index = 0
        self.scores = {"Tech": 0, "Créatif": 0, "Humain": 0, "Ambition": 0}
        self.choix = tk.IntVar()

        self.build_ui()
        self.afficher_question()

    def build_ui(self):
        self.label_titre = tk.Label(self.root, text="", font=("Helvetica", 14, "bold"),
                                    wraplength=550, pady=20)
        self.label_titre.pack()

        self.frame_options = tk.Frame(self.root)
        self.frame_options.pack(pady=10)

        self.radios = []
        for i in range(4):
            rb = tk.Radiobutton(self.frame_options, text="", variable=self.choix,
                                value=i, font=("Helvetica", 11), anchor="w", width=55)
            rb.pack(anchor="w", pady=3)
            self.radios.append(rb)

        self.btn_suivant = tk.Button(self.root, text="Suivant →", font=("Helvetica", 12),
                                     command=self.suivant, bg="#4A90D9", fg="white",
                                     padx=20, pady=8)
        self.btn_suivant.pack(pady=20)

        self.label_prog = tk.Label(self.root, text="", font=("Helvetica", 9), fg="gray")
        self.label_prog.pack()

    def afficher_question(self):
        q = QUESTIONS[self.index]
        self.choix.set(-1)
        self.label_titre.config(text=f"Q{self.index+1}. {q['question']}")
        for i, option in enumerate(q["options"]):
            self.radios[i].config(text=option)
        self.label_prog.config(text=f"Question {self.index+1} / {len(QUESTIONS)}")
        if self.index == len(QUESTIONS) - 1:
            self.btn_suivant.config(text="Voir mon métier ✓")

    def suivant(self):
        if self.choix.get() == -1:
            tk.messagebox.showwarning("Attention", "Choisis une réponse !")
            return

        profil_vote = VOTES[self.index][self.choix.get()]
        self.scores[profil_vote] += 1

        self.index += 1
        if self.index < len(QUESTIONS):
            self.afficher_question()
        else:
            self.afficher_resultat()

    def afficher_resultat(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        meilleur = max(self.scores, key=self.scores.get)
        metier = PROFILS[meilleur]

        tk.Label(self.root, text="🎯 Ton métier idéal :", font=("Helvetica", 16, "bold"),
                 pady=30).pack()
        tk.Label(self.root, text=metier, font=("Helvetica", 20), fg="#4A90D9").pack()
        tk.Label(self.root, text=f"\nProfil dominant : {meilleur}",
                 font=("Helvetica", 11), fg="gray").pack()

        detail = "\n".join([f"{k}: {v} point(s)" for k, v in self.scores.items()])
        tk.Label(self.root, text=f"\n{detail}", font=("Helvetica", 10), fg="gray").pack()

        tk.Button(self.root, text="Recommencer", font=("Helvetica", 11),
                  command=self.recommencer, bg="#E74C3C", fg="white",
                  padx=15, pady=6).pack(pady=30)

    def recommencer(self):
        self.index = 0
        self.scores = {k: 0 for k in self.scores}
        for widget in self.root.winfo_children():
            widget.destroy()
        self.build_ui()
        self.afficher_question()

if __name__ == "__main__":
    import tkinter.messagebox
    root = tk.Tk()  
    app = QuizApp(root)
    root.mainloop()