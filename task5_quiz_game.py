import tkinter as tk
from tkinter import messagebox, ttk
import random
import json

class QuizGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quiz Game - My Daily Work")
        self.root.geometry("700x800")
        self.root.configure(bg='#2c3e50')
        self.root.resizable(False, False)
        
        # Game state
        self.current_question = 0
        self.score = 0
        self.total_questions = 0
        self.questions = []
        self.current_answers = []
        
        # Load questions
        self.load_questions()
        
        self.create_widgets()
        
    def load_questions(self):
        """Load quiz questions"""
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["London", "Berlin", "Paris", "Madrid"],
                "correct": 2
            },
            {
                "question": "Which planet is known as the Red Planet?",
                "options": ["Venus", "Mars", "Jupiter", "Saturn"],
                "correct": 1
            },
            {
                "question": "What is the largest mammal in the world?",
                "options": ["African Elephant", "Blue Whale", "Giraffe", "Hippopotamus"],
                "correct": 1
            },
            {
                "question": "Who painted the Mona Lisa?",
                "options": ["Vincent van Gogh", "Pablo Picasso", "Leonardo da Vinci", "Michelangelo"],
                "correct": 2
            },
            {
                "question": "What is the chemical symbol for gold?",
                "options": ["Ag", "Au", "Fe", "Cu"],
                "correct": 1
            },
            {
                "question": "Which year did World War II end?",
                "options": ["1943", "1944", "1945", "1946"],
                "correct": 2
            },
            {
                "question": "What is the largest ocean on Earth?",
                "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
                "correct": 3
            },
            {
                "question": "Who wrote 'Romeo and Juliet'?",
                "options": ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"],
                "correct": 1
            },
            {
                "question": "What is the square root of 144?",
                "options": ["10", "11", "12", "13"],
                "correct": 2
            },
            {
                "question": "Which element has the chemical symbol 'O'?",
                "options": ["Oxygen", "Osmium", "Oganesson", "Osmium"],
                "correct": 0
            },
            {
                "question": "What is the main component of the Sun?",
                "options": ["Liquid Lava", "Molten Iron", "Hydrogen Gas", "Solid Rock"],
                "correct": 2
            },
            {
                "question": "How many sides does a hexagon have?",
                "options": ["5", "6", "7", "8"],
                "correct": 1
            },
            {
                "question": "Which country is home to the kangaroo?",
                "options": ["New Zealand", "South Africa", "Australia", "India"],
                "correct": 2
            },
            {
                "question": "What is the largest desert in the world?",
                "options": ["Gobi Desert", "Sahara Desert", "Arabian Desert", "Antarctic Desert"],
                "correct": 1
            },
            {
                "question": "Who is known as the 'Father of Computers'?",
                "options": ["Alan Turing", "Charles Babbage", "Bill Gates", "Steve Jobs"],
                "correct": 1
            }
        ]
        
        self.total_questions = len(self.questions)
        
    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="My Daily Work Quiz Game", 
                             font=("Arial", 18, "bold"), bg='#2c3e50', fg='white')
        title_label.pack(pady=20)
        
        # Main frame
        self.main_frame = tk.Frame(self.root, bg='#34495e', relief='raised', bd=3)
        self.main_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Welcome screen
        self.show_welcome_screen()
        
    def show_welcome_screen(self):
        """Show welcome screen"""
        # Clear main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
        # Welcome message
        welcome_label = tk.Label(self.main_frame, 
                               text="Welcome to the Quiz Game!", 
                               font=("Arial", 16, "bold"), bg='#34495e', fg='white')
        welcome_label.pack(pady=30)
        
        # Instructions
        instructions = [
            "• Answer 10 random questions from various topics",
            "• Each correct answer gives you 10 points",
            "• See your final score at the end",
            "• Click 'Start Quiz' to begin!"
        ]
        
        for instruction in instructions:
            inst_label = tk.Label(self.main_frame, text=instruction, 
                                font=("Arial", 12), bg='#34495e', fg='#bdc3c7')
            inst_label.pack(pady=5)
            
        # Start button
        start_button = tk.Button(self.main_frame, text="🎯 Start Quiz", 
                               command=self.start_quiz,
                               bg='#27ae60', fg='white', font=("Arial", 14, "bold"),
                               padx=30, pady=10)
        start_button.pack(pady=30)
        
        # Rules frame
        rules_frame = tk.Frame(self.main_frame, bg='#34495e', relief='sunken', bd=2)
        rules_frame.pack(pady=20, padx=20, fill='x')
        
        tk.Label(rules_frame, text="Quiz Rules:", font=("Arial", 12, "bold"), 
                bg='#34495e', fg='white').pack(anchor='w', padx=10, pady=5)
        
        rules = [
            "✓ Read each question carefully",
            "✓ Select only one answer per question",
            "✓ You can't go back to previous questions",
            "✓ Get instant feedback on your answers",
            "✓ Try to get the highest score possible!"
        ]
        
        for rule in rules:
            rule_label = tk.Label(rules_frame, text=rule, 
                                font=("Arial", 10), bg='#34495e', fg='#bdc3c7')
            rule_label.pack(anchor='w', padx=10, pady=2)
            
    def start_quiz(self):
        """Start the quiz game"""
        # Reset game state
        self.current_question = 0
        self.score = 0
        
        # Shuffle questions
        random.shuffle(self.questions)
        
        # Show first question
        self.show_question()
        
    def show_question(self):
        """Display current question"""
        # Clear main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
        if self.current_question >= 10:  # Show only 10 questions
            self.show_results()
            return
            
        # Progress bar
        progress_frame = tk.Frame(self.main_frame, bg='#34495e')
        progress_frame.pack(fill='x', padx=20, pady=10)
        
        progress_text = f"Question {self.current_question + 1} of 10"
        progress_label = tk.Label(progress_frame, text=progress_text, 
                                font=("Arial", 12, "bold"), bg='#34495e', fg='white')
        progress_label.pack()
        
        # Score display
        score_text = f"Score: {self.score}"
        score_label = tk.Label(progress_frame, text=score_text, 
                             font=("Arial", 12), bg='#34495e', fg='#bdc3c7')
        score_label.pack()
        
        # Question
        question_frame = tk.Frame(self.main_frame, bg='#34495e')
        question_frame.pack(pady=20, padx=20, fill='x')
        
        question_text = self.questions[self.current_question]["question"]
        question_label = tk.Label(question_frame, text=question_text, 
                                font=("Arial", 14, "bold"), bg='#34495e', fg='white',
                                wraplength=600, justify='center')
        question_label.pack(pady=20)
        
        # Options
        options_frame = tk.Frame(self.main_frame, bg='#34495e')
        options_frame.pack(pady=20, padx=20, fill='x')
        
        self.answer_var = tk.IntVar()
        options = self.questions[self.current_question]["options"]
        
        for i, option in enumerate(options):
            option_button = tk.Radiobutton(options_frame, text=option, 
                                         variable=self.answer_var, value=i,
                                         font=("Arial", 12), bg='#34495e', fg='white',
                                         selectcolor='#2c3e50', activebackground='#34495e',
                                         activeforeground='white')
            option_button.pack(anchor='w', pady=5, padx=20)
            
        # Navigation buttons
        button_frame = tk.Frame(self.main_frame, bg='#34495e')
        button_frame.pack(pady=20)
        
        submit_button = tk.Button(button_frame, text="Submit Answer", 
                                command=self.submit_answer,
                                bg='#3498db', fg='white', font=("Arial", 12, "bold"),
                                padx=20, pady=5)
        submit_button.pack(side='left', padx=5)
        
        # Timer (optional feature)
        self.time_left = 30
        self.timer_label = tk.Label(button_frame, text=f"Time: {self.time_left}s", 
                                   font=("Arial", 10), bg='#34495e', fg='#e74c3c')
        self.timer_label.pack(side='right', padx=20)
        
        # Start timer
        self.update_timer()
        
    def update_timer(self):
        """Update countdown timer"""
        try:
            if self.time_left > 0 and hasattr(self, 'timer_label') and self.timer_label.winfo_exists():
                self.timer_label.config(text=f"Time: {self.time_left}s")
                self.time_left -= 1
                self.root.after(1000, self.update_timer)
            elif self.time_left <= 0 and hasattr(self, 'timer_label') and self.timer_label.winfo_exists():
                # Time's up
                self.timer_label.config(text="Time's up!", fg='#e74c3c')
                self.submit_answer()
        except tk.TclError:
            # Timer label was destroyed, stop the timer
            pass
            
    def submit_answer(self):
        """Submit current answer and move to next question"""
        selected_answer = self.answer_var.get()
        
        if selected_answer == -1:
            messagebox.showwarning("Warning", "Please select an answer!")
            return
            
        correct_answer = self.questions[self.current_question]["correct"]
        
        # Check if answer is correct
        if selected_answer == correct_answer:
            self.score += 10
            messagebox.showinfo("Correct!", "🎉 Great job! That's the right answer!")
        else:
            correct_option = self.questions[self.current_question]["options"][correct_answer]
            messagebox.showinfo("Incorrect", 
                              f"❌ Sorry, that's wrong.\nThe correct answer was: {correct_option}")
            
        # Stop the timer
        self.time_left = 0
        
        # Move to next question
        self.current_question += 1
        self.show_question()
        
    def show_results(self):
        """Display final results"""
        # Clear main frame
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
        # Results title
        results_label = tk.Label(self.main_frame, text="Quiz Complete!", 
                               font=("Arial", 18, "bold"), bg='#34495e', fg='white')
        results_label.pack(pady=30)
        
        # Score display
        score_frame = tk.Frame(self.main_frame, bg='#34495e')
        score_frame.pack(pady=20)
        
        final_score = f"Final Score: {self.score}/100"
        score_label = tk.Label(score_frame, text=final_score, 
                             font=("Arial", 16, "bold"), bg='#34495e', fg='white')
        score_label.pack()
        
        # Performance message
        if self.score >= 90:
            performance = "🏆 Excellent! Outstanding performance!"
            color = "#27ae60"
        elif self.score >= 70:
            performance = "🎯 Good job! Well done!"
            color = "#2ecc71"
        elif self.score >= 50:
            performance = "👍 Not bad! Keep practicing!"
            color = "#f39c12"
        else:
            performance = "📚 Keep learning! You can do better!"
            color = "#e74c3c"
            
        performance_label = tk.Label(score_frame, text=performance, 
                                   font=("Arial", 14), bg='#34495e', fg=color)
        performance_label.pack(pady=10)
        
        # Statistics
        stats_frame = tk.Frame(self.main_frame, bg='#34495e')
        stats_frame.pack(pady=20)
        
        correct_answers = self.score // 10
        accuracy = (correct_answers / 10) * 100
        
        stats_text = f"Correct Answers: {correct_answers}/10 ({accuracy:.0f}%)"
        stats_label = tk.Label(stats_frame, text=stats_text, 
                             font=("Arial", 12), bg='#34495e', fg='#bdc3c7')
        stats_label.pack()
        
        # Action buttons
        button_frame = tk.Frame(self.main_frame, bg='#34495e')
        button_frame.pack(pady=30)
        
        play_again_button = tk.Button(button_frame, text="🔄 Play Again", 
                                    command=self.start_quiz,
                                    bg='#3498db', fg='white', font=("Arial", 12, "bold"),
                                    padx=20, pady=5)
        play_again_button.pack(side='left', padx=5)
        
        home_button = tk.Button(button_frame, text="🏠 Back to Home", 
                              command=self.show_welcome_screen,
                              bg='#95a5a6', fg='white', font=("Arial", 12, "bold"),
                              padx=20, pady=5)
        home_button.pack(side='left', padx=5)
        
        # Share score (optional)
        share_button = tk.Button(button_frame, text="📤 Share Score", 
                               command=self.share_score,
                               bg='#e74c3c', fg='white', font=("Arial", 12, "bold"),
                               padx=20, pady=5)
        share_button.pack(side='left', padx=5)
        
    def share_score(self):
        """Share score (placeholder for social media integration)"""
        share_text = f"I scored {self.score}/100 on the My Daily Work Quiz Game! 🎯"
        messagebox.showinfo("Share Score", 
                          f"Share this message on social media:\n\n{share_text}\n\n"
                          "Don't forget to tag @mydailywork and use #mydailywork #pythonprogramming!")

def main():
    root = tk.Tk()
    app = QuizGameApp(root)
    root.mainloop()

if __name__ == "__main__":
    main() 