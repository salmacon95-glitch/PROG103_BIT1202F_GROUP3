import tkinter as tk
from tkinter import ttk, messagebox

# Colors - Monochromatic Theme (Modern Dark)
BG_COLOR = "#1D1D1D"
SIDEBAR_COLOR = "#064674"
CARD_COLOR = "#252525"
ACCENT_COLOR = "#FFFFFF"
TEXT_COLOR =   "#97D3E8"  # Dark Teal for sidebar visibility
SECONDARY_TEXT = "#A0A0A0"
HOVER_COLOR = "#97b1c3"
BUTTON_BG = "#2D2D2D"
TEAL_ACCENT = "#056D6D"  # Brighter teal for highlights


class ClinicApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Clinic Queue Management System")
        self.root.geometry("1000x650")
        self.root.configure(bg=BG_COLOR)

        # Patient Data
        self.patients = []

        self.setup_styles()
        self.create_layout()
        self.show_page("Summary")

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        # General Styles
        style.configure("TFrame", background=BG_COLOR)
        style.configure("Sidebar.TFrame", background=SIDEBAR_COLOR)

        # Label Styles
        style.configure("Title.TLabel",
                        background=BG_COLOR,
                        foreground=ACCENT_COLOR,
                        font=("Helvetica", 24, "bold"))

        style.configure("Sidebar.TButton",
                        background=SIDEBAR_COLOR,
                        foreground=TEXT_COLOR,
                        font=("Helvetica", 12),
                        borderwidth=0,
                        focuscolor=SIDEBAR_COLOR,
                        padding=15)

        style.map("Sidebar.TButton",
                  background=[('active', HOVER_COLOR), ('pressed', HOVER_COLOR)])

        # Card Style
        style.configure("Card.TFrame", background=CARD_COLOR)

        # Entries
        style.configure("Custom.TEntry", padding=5)

    def create_layout(self):
        # Sidebar
        self.sidebar = tk.Frame(self.root, bg=SIDEBAR_COLOR, width=250)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Logo Section
        logo_frame = tk.Frame(self.sidebar, bg=SIDEBAR_COLOR, pady=40)
        logo_frame.pack()

        tk.Label(logo_frame, text="Patient",
                 bg=SIDEBAR_COLOR, fg=ACCENT_COLOR,
                 font=("Helvetica", 24, "bold")).pack(side="left")
        tk.Label(logo_frame, text="Klinic",
                 bg=SIDEBAR_COLOR, fg=TEAL_ACCENT,
                 font=("Helvetica", 24, "bold")).pack(side="left")

        menu_items = [
            ("Dashboard", "Summary"),
            ("Register Patient", "Register"),
            ("Current Queue", "Queue"),
            ("Search Patient", "Search")
        ]

        self.nav_buttons = {}
        for text, page_id in menu_items:
            btn = tk.Button(self.sidebar, text=text,
                            bg=SIDEBAR_COLOR, fg=TEXT_COLOR,
                            activebackground=SIDEBAR_COLOR,
                            activeforeground=TEAL_ACCENT,
                            bd=1, relief="flat",
                            highlightthickness=1,
                            highlightbackground=SIDEBAR_COLOR,
                            font=("Helvetica", 15, "bold"),
                            anchor="w", padx=30, pady=15,
                            cursor="hand2",
                            command=lambda p=page_id: self.show_page(p))
            btn.pack(fill="x")

            # Hover bindings
            btn.bind("<Enter>", lambda e, b=btn: self.on_btn_hover(b))
            btn.bind("<Leave>", lambda e, b=btn, p=page_id: self.on_btn_leave(b, p))

            self.nav_buttons[page_id] = btn

        # Sign Out Button at bottom
        self.exit_btn = tk.Button(self.sidebar, text="Sign Out",
                                  bg=SIDEBAR_COLOR, fg="#FF5555",  # Reddish for exit
                                  activebackground="#1A1A1A",
                                  activeforeground="#FF5555",
                                  bd=0, relief="flat",
                                  highlightthickness=0,
                                  font=("Helvetica", 16, "bold"),
                                  anchor="w", padx=30, pady=20,
                                  cursor="hand2",
                                  command=self.root.destroy)
        self.exit_btn.pack(side="bottom", fill="x", pady=20)

        # Hover for exit button
        self.exit_btn.bind("<Enter>", lambda e: self.exit_btn.configure(bg="#2A1A1A", highlightbackground="#FF5555",
                                                                        highlightthickness=1, bd=0))
        self.exit_btn.bind("<Leave>", lambda e: self.exit_btn.configure(bg=SIDEBAR_COLOR, highlightthickness=0))

        # Main Content Area
        self.content_area = tk.Frame(self.root, bg=BG_COLOR)
        self.content_area.pack(side="right", expand=True, fill="both", padx=40, pady=40)

    def on_btn_hover(self, btn):
        btn.configure(bg=SIDEBAR_COLOR, highlightbackground=TEXT_COLOR, bd=1)

    def on_btn_leave(self, btn, page_id=None):
        # If it's a sidebar button, keep highlight if active
        is_active = hasattr(self, 'current_page') and self.current_page == page_id
        if is_active:
            btn.configure(bg=HOVER_COLOR, highlightbackground=TEAL_ACCENT)
        else:
            btn.configure(bg=SIDEBAR_COLOR, highlightbackground=SIDEBAR_COLOR)

    def on_action_btn_hover(self, btn):
        btn.configure(bg=BG_COLOR, highlightbackground=TEXT_COLOR, highlightthickness=2, bd=0)

    def on_action_btn_leave(self, btn, original_bg):
        btn.configure(bg=original_bg, highlightthickness=0, bd=0)

    def clear_content(self):
        for widget in self.content_area.winfo_children():
            widget.destroy()

    def show_page(self, page_id):
        self.current_page = page_id
        self.clear_content()

        # Update Nav Highlight
        for pid, btn in self.nav_buttons.items():
            if pid == page_id:
                btn.configure(bg=HOVER_COLOR, fg=TEAL_ACCENT, highlightbackground=TEAL_ACCENT)
            else:
                btn.configure(bg=SIDEBAR_COLOR, fg=TEXT_COLOR, highlightbackground=SIDEBAR_COLOR)

        if page_id == "Summary":
            self.render_summary()
        elif page_id == "Register":
            self.render_register()
        elif page_id == "Queue":
            self.render_queue()
        elif page_id == "Search":
            self.render_search()

    def render_summary(self):
        header_frame = tk.Frame(self.content_area, bg=BG_COLOR)
        header_frame.pack(anchor="w", pady=(0, 30))

        tk.Label(header_frame, text="Patient",
                 bg=BG_COLOR, fg=ACCENT_COLOR,
                 font=("Helvetica", 32, "bold")).pack(side="left")
        tk.Label(header_frame, text="Klinic",
                 bg=BG_COLOR, fg=TEAL_ACCENT,
                 font=("Helvetica", 32, "bold")).pack(side="left")
        tk.Label(header_frame, text=" Dashboard",
                 bg=BG_COLOR, fg=SECONDARY_TEXT,
                 font=("Helvetica", 32, "bold")).pack(side="left")

        stats_frame = tk.Frame(self.content_area, bg=BG_COLOR)
        stats_frame.pack(fill="x")

        total = len(self.patients)
        emergency = sum(1 for p in self.patients if p['emergency'] == 'yes')
        normal = total - emergency

        self.create_stat_card(stats_frame, "Total Patients", str(total), 0)
        self.create_stat_card(stats_frame, "Emergency Cases", str(emergency), 1)
        self.create_stat_card(stats_frame, "Normal Case", str(normal), 2)

        # Quick Action
        tk.Label(self.content_area, text="Next Patient Processing",
                 bg=BG_COLOR, fg=ACCENT_COLOR,
                 font=("Helvetica", 20, "bold")).pack(anchor="w", pady=(50, 20))

        proc_btn = tk.Button(self.content_area, text="Process Next Patient",
                             bg=TEAL_ACCENT, fg=SIDEBAR_COLOR,
                             font=("Helvetica", 14, "bold"),
                             padx=30, pady=10, bd=0,
                             highlightthickness=0,
                             cursor="hand2",
                             command=self.process_patient)
        proc_btn.pack(anchor="w")
        proc_btn.bind("<Enter>", lambda e, b=proc_btn: self.on_action_btn_hover(b))
        proc_btn.bind("<Leave>", lambda e, b=proc_btn: self.on_action_btn_leave(b, TEAL_ACCENT))

    def create_stat_card(self, parent, title, value, col):
        card = tk.Frame(parent, bg=CARD_COLOR, padx=25, pady=25)
        card.grid(row=0, column=col, padx=10, sticky="nsew")
        parent.columnconfigure(col, weight=1)

        tk.Label(card, text=title, bg=CARD_COLOR, fg=SECONDARY_TEXT,
                 font=("Helvetica", 14, "bold")).pack(anchor="w")
        tk.Label(card, text=value, bg=CARD_COLOR, fg=ACCENT_COLOR,
                 font=("Helvetica", 26, "bold")).pack(anchor="w", pady=(10, 0))

    def render_register(self):
        tk.Label(self.content_area, text="Register New Patient",
                 bg=BG_COLOR, fg=ACCENT_COLOR,
                 font=("Helvetica", 26, "bold")).pack(anchor="w", pady=(0, 30))

        form_frame = tk.Frame(self.content_area, bg=BG_COLOR)
        form_frame.pack(fill="x")

        self.entries = {}
        fields = [
            ("Name", "entry"),
            ("Age", "entry"),
            ("Gender", "entry"),
            ("Sickness", "entry"),
            ("Emergency Case? (Yes/No)", "entry")
        ]

        for i, (label_text, type) in enumerate(fields):
            tk.Label(form_frame, text=label_text, bg=BG_COLOR, fg=SECONDARY_TEXT,
                     font=("Helvetica", 14)).grid(row=i * 2, column=0, sticky="w", pady=(10, 0))

            entry = tk.Entry(form_frame, bg=CARD_COLOR, fg=ACCENT_COLOR,
                             insertbackground=TEAL_ACCENT, bd=0,
                             font=("Helvetica", 13), width=45)
            entry.grid(row=i * 2 + 1, column=0, sticky="w", pady=(5, 15), ipady=12, ipadx=10)
            self.entries[label_text] = entry

        reg_btn = tk.Button(self.content_area, text="Complete Registration",
                            bg=TEAL_ACCENT, fg=SIDEBAR_COLOR,
                            font=("Helvetica", 14, "bold"),
                            padx=40, pady=15, bd=0, cursor="hand2",
                            highlightthickness=0,
                            command=self.submit_registration)
        reg_btn.pack(anchor="w", pady=30)
        reg_btn.bind("<Enter>", lambda e, b=reg_btn: self.on_action_btn_hover(b))
        reg_btn.bind("<Leave>", lambda e, b=reg_btn: self.on_action_btn_leave(b, TEAL_ACCENT))

    def submit_registration(self):
        name = self.entries["Name"].get().strip()
        age_raw = self.entries["Age"].get().strip()
        gender = self.entries["Gender"].get().strip().lower()
        sickness = self.entries["Sickness"].get().strip()
        emergency = self.entries["Emergency Case? (Yes/No)"].get().strip().lower()

        # Validation
        if not name or not name.replace(" ", "").isalpha():
            messagebox.showerror("Error", "Valid name required.")
            return

        try:
            age = int(age_raw)
            if age <= 0: raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Age must be a positive number.")
            return

        if gender not in ["male", "female", "other"] and not gender.isalpha():
            messagebox.showerror("Error", "Valid gender required.")
            return

        if not sickness:
            messagebox.showerror("Error", "Sickness cannot be empty.")
            return

        if emergency not in ["yes", "no"]:
            messagebox.showerror("Error", "Please enter 'Yes' or 'No' for emergency status.")
            return

        patient = {
            "name": name.title(),
            "age": age,
            "gender": gender.title(),
            "sickness": sickness.title(),
            "emergency": emergency
        }

        if emergency == "yes":
            self.patients.insert(0, patient)
            messagebox.showinfo("Success", f"Emergency patient {name.title()} added to front of queue.")
        else:
            self.patients.append(patient)
            messagebox.showinfo("Success", f"Patient {name.title()} registered successfully.")

        self.show_page("Summary")

    def render_queue(self):
        tk.Label(self.content_area, text="Current Waiting List",
                 bg=BG_COLOR, fg=ACCENT_COLOR,
                 font=("Helvetica", 24, "bold")).pack(anchor="w", pady=(0, 20))

        # Treeview for Queue
        style = ttk.Style()
        style.configure("Treeview",
                        background=CARD_COLOR,
                        foreground=TEXT_COLOR,
                        fieldbackground=CARD_COLOR,
                        borderwidth=0,
                        font=("Helvetica", 10))
        style.configure("Treeview.Heading",
                        background=SIDEBAR_COLOR,
                        foreground=ACCENT_COLOR,
                        font=("Helvetica", 10, "bold"))

        columns = ("pos", "name", "age", "gender", "sickness", "emergency")
        tree = ttk.Treeview(self.content_area, columns=columns, show="headings", height=15)

        tree.heading("pos", text="#")
        tree.heading("name", text="Name")
        tree.heading("age", text="Age")
        tree.heading("gender", text="Gender")
        tree.heading("sickness", text="Sickness")
        tree.heading("emergency", text="Emergency")

        tree.column("pos", width=50, anchor="center")
        tree.column("name", width=150)
        tree.column("age", width=50, anchor="center")
        tree.column("gender", width=100)
        tree.column("sickness", width=150)
        tree.column("emergency", width=100, anchor="center")

        for i, p in enumerate(self.patients, 1):
            tree.insert("", "end", values=(i, p['name'], p['age'], p['gender'], p['sickness'], p['emergency'].upper()))

        tree.pack(fill="both", expand=True)

    def render_search(self):
        tk.Label(self.content_area, text="Search Patients",
                 bg=BG_COLOR, fg=ACCENT_COLOR,
                 font=("Helvetica", 24, "bold")).pack(anchor="w", pady=(0, 20))

        search_frame = tk.Frame(self.content_area, bg=BG_COLOR)
        search_frame.pack(fill="x", pady=10)

        self.search_entry = tk.Entry(search_frame, bg=CARD_COLOR, fg=ACCENT_COLOR,
                                     insertbackground=TEAL_ACCENT,
                                     bd=0, font=("Helvetica", 14), width=35)
        self.search_entry.pack(side="left", ipady=10, ipadx=10)

        search_btn = tk.Button(search_frame, text="Search",
                               bg=TEAL_ACCENT, fg=SIDEBAR_COLOR,
                               font=("Helvetica", 11, "bold"),
                               padx=25, pady=10, bd=0, cursor="hand2",
                               highlightthickness=0,
                               command=self.perform_search)
        search_btn.pack(side="left", padx=10)
        search_btn.bind("<Enter>", lambda e, b=search_btn: self.on_action_btn_hover(b))
        search_btn.bind("<Leave>", lambda e, b=search_btn: self.on_action_btn_leave(b, TEAL_ACCENT))

        self.search_results = tk.Frame(self.content_area, bg=BG_COLOR)
        self.search_results.pack(fill="both", expand=True, pady=20)

    def perform_search(self):
        query = self.search_entry.get().strip().lower()
        for widget in self.search_results.winfo_children():
            widget.destroy()

        found = [p for p in self.patients if query in p['name'].lower()]

        if not found:
            tk.Label(self.search_results, text="No patients found matching that name.",
                     bg=BG_COLOR, fg=SECONDARY_TEXT, font=("Helvetica", 12)).pack(pady=20)
        else:
            for p in found:
                result_card = tk.Frame(self.search_results, bg=CARD_COLOR, padx=20, pady=15)
                result_card.pack(fill="x", pady=5)

                info = f"{p['name']} ({p['age']}y {p['gender']}) - {p['sickness']} | EMERGENCY: {p['emergency'].upper()}"
                tk.Label(result_card, text=info, bg=CARD_COLOR, fg=ACCENT_COLOR,
                         font=("Helvetica", 11)).pack(side="left")

    def process_patient(self):
        if not self.patients:
            messagebox.showinfo("Info", "No patients available in the queue.")
            return

        next_patient = self.patients.pop(0)
        messagebox.showinfo("Processing",
                            f"Now Processing:\n\nName: {next_patient['name']}\nSickness: {next_patient['sickness']}\nEmergency: {next_patient['emergency'].upper()}")
        self.show_page("Summary")


if __name__ == "__main__":
    root = tk.Tk()
    app = ClinicApp(root)
    root.mainloop()
