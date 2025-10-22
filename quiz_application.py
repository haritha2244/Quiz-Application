import tkinter as tk
from tkinter import messagebox

# Sample quiz questions (edit as needed)
questions = [
    {
        "question": "Which gas do plants release during photosynthesis ?",
        "options": ["Hydrogen", "Oxygen", "Nitrogen", "Carbon Dioxide"],
        "answer": "Oxygen"
    },
    {
        "question": "How many players are there in a cricket team ?",
        "options": ["9", "10", "11", "13"],
        "answer": "11"
    },
    {
        "question": "What is the largest organ in the human body ?",
        "options": ["Liver", "Brain", "Skin", "Heart"],
        "answer": "Skin"
    },
    {
        "question": "What is the largest organ in the human body?",
        "options": ["Buzz Aldrin", " Yuri Gagarin ", "Neil Armstrong", "Michael Collins"],
        "answer": "Neil Armstrong"
    },
    {
        "question": "Which festival is known as the Festival of Lights?",
        "options": ["Holi", "Diwali", " Eid", "Christmas"],
        "answer": "Diwali"
    }
]

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Application")
        self.root.geometry("500x400")
        self.root.configure(bg="#87CEEB")  # Light blue background

        self.current_question = 0
        self.score = 0
        self.selected_answer = tk.StringVar()

        # Frames for different screens
        self.start_frame = tk.Frame(root, bg="#87CEEB")
        self.quiz_frame = tk.Frame(root, bg="#87CEEB")
        self.result_frame = tk.Frame(root, bg="#87CEEB")

        self.create_start_screen()
        self.create_quiz_screen()
        self.create_result_screen()

        self.show_start_screen()

    def create_start_screen(self):
        tk.Label(self.start_frame, text="Welcome to the Quiz App!", font=("Arial", 20, "bold"), bg="#87CEEB", fg="white").pack(pady=20)
        tk.Label(self.start_frame, text="Test your knowledge with 5 questions.", font=("Arial", 14), bg="#87CEEB", fg="white").pack(pady=10)
        tk.Button(self.start_frame, text="Start Quiz", font=("Arial", 16), bg="#4CAF50", fg="white", command=self.start_quiz).pack(pady=20)

    def create_quiz_screen(self):
        self.question_label = tk.Label(self.quiz_frame, text="", font=("Arial", 16), bg="#87CEEB", fg="white", wraplength=400)
        self.question_label.pack(pady=20)

        self.option_buttons = []
        for i in range(4):
            btn = tk.Radiobutton(self.quiz_frame, text="", variable=self.selected_answer, value="", font=("Arial", 12), bg="#87CEEB", fg="white", selectcolor="#4682B4")
            btn.pack(anchor="w", padx=50)
            self.option_buttons.append(btn)

        self.next_button = tk.Button(self.quiz_frame, text="Next", font=("Arial", 14), bg="#2196F3", fg="white", command=self.next_question)
        self.next_button.pack(pady=20)

        self.progress_label = tk.Label(self.quiz_frame, text="", font=("Arial", 12), bg="#87CEEB", fg="white")
        self.progress_label.pack()

    def create_result_screen(self):
        self.result_label = tk.Label(self.result_frame, text="", font=("Arial", 18, "bold"), bg="#87CEEB", fg="white")
        self.result_label.pack(pady=20)
        tk.Button(self.result_frame, text="Restart Quiz", font=("Arial", 16), bg="#FF9800", fg="white", command=self.restart_quiz).pack(pady=10)
        tk.Button(self.result_frame, text="Exit", font=("Arial", 16), bg="#F44336", fg="white", command=self.root.quit).pack(pady=10)

    def show_start_screen(self):
        self.start_frame.pack(fill="both", expand=True)
        self.quiz_frame.pack_forget()
        self.result_frame.pack_forget()

    def start_quiz(self):
        self.current_question = 0
        self.score = 0
        self.selected_answer.set("")
        self.load_question()
        self.start_frame.pack_forget()
        self.quiz_frame.pack(fill="both", expand=True)

    def load_question(self):
        if self.current_question < len(questions):
            q = questions[self.current_question]
            self.question_label.config(text=q["question"])
            for i, option in enumerate(q["options"]):
                self.option_buttons[i].config(text=option, value=option)
            self.progress_label.config(text=f"Question {self.current_question + 1} of {len(questions)}")
            self.next_button.config(text="Next" if self.current_question < len(questions) - 1 else "Finish")
        else:
            self.show_results()

    def next_question(self):
        if not self.selected_answer.get():
            messagebox.showwarning("Warning", "Please select an answer!")
            return

        q = questions[self.current_question]
        if self.selected_answer.get() == q["answer"]:
            self.score += 1

        self.current_question += 1
        self.selected_answer.set("")
        self.load_question()

    def show_results(self):
        self.quiz_frame.pack_forget()
        self.result_frame.pack(fill="both", expand=True)
        self.result_label.config(text=f"You scored {self.score} out of {len(questions)}!\n{'Great job!' if self.score > len(questions)//2 else 'Try again!'}")

    def restart_quiz(self):
        self.show_start_screen()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()