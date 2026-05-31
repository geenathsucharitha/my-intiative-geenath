import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3                              # <--- ADD THIS LINE HERE
import calendar
from datetime import datetime, date

class MaterialDatePicker(tk.Toplevel):
    """A Material Design inspired custom calendar picker."""
    def __init__(self, parent, initial_date_str=None, callback=None):
        super().__init__(parent)
        self.callback = callback
        self.title("Select Date")
        self.geometry("280x420")
        self.configure(bg="#ffffff")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        # Center relative to parent
        x = parent.winfo_x() + (parent.winfo_width() // 2) - 140
        y = parent.winfo_y() + (parent.winfo_height() // 2) - 210
        self.geometry(f"+{x}+{y}")

        # Parse initial date
        try:
            self.current_date = datetime.strptime(initial_date_str, "%Y-%m-%d").date()
        except:
            self.current_date = date.today()

        self.displayed_year = self.current_date.year
        self.displayed_month = self.current_date.month
        self.selected_date = self.current_date

        # --- MATERIAL HEADER ---
        self.header_frame = tk.Frame(self, bg="#2196F3", padx=20, pady=15)
        self.header_frame.pack(fill="x")

        self.lbl_header_year = tk.Label(self.header_frame, text=str(self.selected_date.year), 
                                        fg="#bbdefb", bg="#2196F3", font=("Arial", 10, "bold"), anchor="w")
        self.lbl_header_year.pack(fill="x")

        self.lbl_header_full = tk.Label(self.header_frame, text=self.selected_date.strftime("%a, %b %d"), 
                                        fg="#ffffff", bg="#2196F3", font=("Arial", 18, "bold"), anchor="w")
        self.lbl_header_full.pack(fill="x", pady=(2, 0))

        # --- CALENDAR NAVIGATOR ---
        nav_frame = tk.Frame(self, bg="#ffffff", pady=10)
        nav_frame.pack(fill="x", padx=10)

        self.btn_prev = tk.Button(nav_frame, text="<", fg="#5f6368", bg="#ffffff", font=("Arial", 11, "bold"),
                                  relief="flat", bd=0, width=3, cursor="hand2", command=self.prev_month)
        self.btn_prev.pack(side="left")

        self.lbl_month_year = tk.Label(nav_frame, text="", fg="#202124", bg="#ffffff", font=("Arial", 10, "bold"))
        self.lbl_month_year.pack(side="left", fill="x", expand=True)

        self.btn_next = tk.Button(nav_frame, text=">", fg="#5f6368", bg="#ffffff", font=("Arial", 11, "bold"),
                                  relief="flat", bd=0, width=3, cursor="hand2", command=self.next_month)
        self.btn_next.pack(side="right")

        # --- DAY HEADERS ---
        days_frame = tk.Frame(self, bg="#ffffff")
        days_frame.pack(fill="x", padx=15)
        for i, day_name in enumerate(["S", "M", "T", "W", "T", "F", "S"]):
            lbl = tk.Label(days_frame, text=day_name, fg="#70757a", bg="#ffffff", font=("Arial", 9), width=4, height=1)
            lbl.grid(row=0, column=i, pady=2)

        # --- GRID CANVAS BLOCK FOR DAYS ---
        self.grid_frame = tk.Frame(self, bg="#ffffff")
        self.grid_frame.pack(fill="both", expand=True, padx=15, pady=5)

        # --- FOOTER ACTION BUTTONS ---
        footer_frame = tk.Frame(self, bg="#ffffff", padx=15, pady=10)
        footer_frame.pack(fill="x", side="bottom")

        tk.Button(footer_frame, text="OK", fg="#2196F3", bg="#ffffff", font=("Arial", 9, "bold"),
                  relief="flat", bd=0, cursor="hand2", command=self.confirm_selection).pack(side="right", padx=5)
        tk.Button(footer_frame, text="CANCEL", fg="#2196F3", bg="#ffffff", font=("Arial", 9, "bold"),
                  relief="flat", bd=0, cursor="hand2", command=self.destroy).pack(side="right", padx=5)

        self.draw_month_grid()

    def draw_month_grid(self):
        for widget in self.grid_frame.winfo_children():
            widget.destroy()

        self.lbl_month_year.config(text=f"{calendar.month_name[self.displayed_month]} {self.displayed_year}")
        
        # Adjust weekday index to match Sunday starting index format layout
        cal = calendar.Calendar(firstweekday=6) 
        month_days = cal.monthdayscalendar(self.displayed_year, self.displayed_month)

        for r_idx, week in enumerate(month_days):
            for c_idx, day in enumerate(week):
                if day == 0:
                    lbl_empty = tk.Label(self.grid_frame, bg="#ffffff", width=4, height=2)
                    lbl_empty.grid(row=r_idx, column=c_idx)
                    continue

                is_selected = (day == self.selected_date.day and 
                               self.displayed_month == self.selected_date.month and 
                               self.displayed_year == self.selected_date.year)

                if is_selected:
                    # FIXED: Removed 'bdf=0' typo and matched sizes to keep text beautifully visible
                    btn_day = tk.Label(self.grid_frame, text=str(day), fg="#ffffff", bg="#2196F3",
                                       font=("Arial", 9, "bold"), width=4, height=2, cursor="hand2")
                else:
                    btn_day = tk.Label(self.grid_frame, text=str(day), fg="#202124", bg="#ffffff",
                                       font=("Arial", 9), width=4, height=2, cursor="hand2")

                btn_day.bind("<Button-1>", lambda e, d=day: self.select_day(d))
                btn_day.grid(row=r_idx, column=c_idx, pady=1)

    def select_day(self, day):
        self.selected_date = date(self.displayed_year, self.displayed_month, day)
        self.lbl_header_year.config(text=str(self.selected_date.year))
        self.lbl_header_full.config(text=self.selected_date.strftime("%a, %b %d"))
        self.draw_month_grid()

    def prev_month(self):
        self.displayed_month -= 1
        if self.displayed_month < 1:
            self.displayed_month = 12
            self.displayed_year -= 1
        self.draw_month_grid()

    def next_month(self):
        self.displayed_month += 1
        if self.displayed_month > 12:
            self.displayed_month = 1
            self.displayed_year += 1
        self.draw_month_grid()

    def confirm_selection(self):
        if self.callback:
            self.callback(self.selected_date.strftime("%Y-%m-%d"))
        self.destroy()

class AnalogClockPicker(tk.Toplevel):
    def __init__(self, parent, initial_time="08:30", callback=None):
        super().__init__(parent)
        self.callback = callback
        self.title("Select Time")
        self.geometry("280x400") 
        self.configure(bg="#2d2e30")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        
        x = parent.winfo_x() + (parent.winfo_width() // 2) - 140
        y = parent.winfo_y() + (parent.winfo_height() // 2) - 200
        self.geometry(f"+{x}+{y}")
        
        try:
            h24, self.minutes = map(int, initial_time.split(":"))
            if h24 >= 12:
                self.period = "PM"
                self.hours = h24 - 12 if h24 > 12 else 12
            else:
                self.period = "AM"
                self.hours = h24 if h24 > 0 else 12
        except:
            self.hours, self.minutes, self.period = 8, 30, "AM"
            
        self.current_mode = "hour" 
        self.is_dragging = False
        
        self.lbl_mode_status = tk.Label(self, text="MODE: ADJUST HOUR", fg="#ffffff", bg="#2d2e30", font=("Arial", 9, "bold"))
        self.lbl_mode_status.pack(pady=(8, 0))
        
        self.time_frame = tk.Frame(self, bg="#2d2e30")
        self.time_frame.pack(pady=(0, 5))
        
        self.lbl_hour = tk.Label(self.time_frame, text="", fg="#ffffff", bg="#2d2e30", font=("Arial", 18, "bold"), cursor="hand2")
        self.lbl_hour.pack(side="left")
        self.lbl_hour.bind("<Button-1>", lambda e: self.switch_mode("hour"))
        
        tk.Label(self.time_frame, text=":", fg="#ffffff", bg="#2d2e30", font=("Arial", 18, "bold")).pack(side="left")
        
        self.lbl_minute = tk.Label(self.time_frame, text="", fg="#ffffff", bg="#2d2e30", font=("Arial", 18, "bold"), cursor="hand2")
        self.lbl_minute.pack(side="left")
        self.lbl_minute.bind("<Button-1>", lambda e: self.switch_mode("minute"))
        
        self.lbl_period = tk.Label(self.time_frame, text="", fg="#f1c40f", bg="#2d2e30", font=("Arial", 14, "bold"))
        self.lbl_period.pack(side="left", padx=8)
        
        self.canvas = tk.Canvas(self, width=220, height=220, bg="#202123", bd=0, highlightthickness=0)
        self.canvas.pack(pady=5)
        
        self.canvas.create_oval(10, 10, 210, 210, outline="#a0a0a2", width=2)
        
        for i in range(12):
            angle = math.radians(i * 30)
            x1 = 110 + 92 * math.sin(angle)
            y1 = 110 - 92 * math.cos(angle)
            x2 = 110 + 100 * math.sin(angle)
            y2 = 110 - 100 * math.cos(angle)
            self.canvas.create_line(x1, y1, x2, y2, fill="#a0a0a2", width=2)
            
            val = 12 if i == 0 else i
            tx = 110 + 76 * math.sin(angle)
            ty = 110 - 76 * math.cos(angle)
            self.canvas.create_text(tx, ty, text=str(val), fill="#ffffff", font=("Arial", 9, "bold"))
            
        self.hour_hand = self.canvas.create_line(110, 110, 110, 65, fill="#ffffff", width=4, capstyle="round")
        self.minute_hand = self.canvas.create_line(110, 110, 110, 48, fill="#f1c40f", width=2, capstyle="round")
        self.center_pin = self.canvas.create_oval(104, 104, 116, 116, fill="#ffffff", outline="")

        self.canvas.bind("<Button-1>", self.process_click)
        self.canvas.bind("<B1-Motion>", self.process_drag)
        self.canvas.bind("<ButtonRelease-1>", self.process_release)
        
        self.period_frame = tk.Frame(self, bg="#2d2e30")
        self.period_frame.pack(pady=5)
        
        self.btn_am = tk.Button(self.period_frame, text="AM", font=("Arial", 9, "bold"), relief="flat", bd=0, width=6, cursor="hand2")
        self.btn_am.pack(side="left", padx=4)
        self.btn_am.config(command=lambda: self.set_period("AM"))
        
        self.btn_pm = tk.Button(self.period_frame, text="PM", font=("Arial", 9, "bold"), relief="flat", bd=0, width=6, cursor="hand2")
        self.btn_pm.pack(side="left", padx=4)
        self.btn_pm.config(command=lambda: self.set_period("PM"))
        
        self.update_clock_hands()
        
        btn_frame = tk.Frame(self, bg="#2d2e30")
        btn_frame.pack(fill="x", side="bottom", pady=10, padx=20)
        
        tk.Button(btn_frame, text="OK", fg="#202123", bg="#f1c40f", font=("Arial", 9, "bold"), 
                  relief="flat", width=8, command=self.confirm_selection).pack(side="right")
        tk.Button(btn_frame, text="Cancel", fg="#ffffff", bg="#202123", font=("Arial", 9), 
                  relief="flat", width=8, command=self.destroy).pack(side="right", padx=10)

    def switch_mode(self, target_mode):
        self.current_mode = target_mode
        self.update_clock_hands()

    def set_period(self, target_period):
        self.period = target_period
        self.update_clock_hands()

    def update_clock_hands(self):
        hr_angle = math.radians((self.hours % 12) * 30 + self.minutes * 0.5)
        hr_x = 110 + 50 * math.sin(hr_angle)
        hr_y = 110 - 50 * math.cos(hr_angle)
        self.canvas.coords(self.hour_hand, 110, 110, hr_x, hr_y)
        
        min_angle = math.radians(self.minutes * 6)
        min_x = 110 + 68 * math.sin(min_angle)
        min_y = 110 - 68 * math.cos(min_angle)
        self.canvas.coords(self.minute_hand, 110, 110, min_x, min_y)
        
        self.lbl_hour.config(text=f"{self.hours:02d}")
        self.lbl_minute.config(text=f"{self.minutes:02d}")
        self.lbl_period.config(text=self.period)
        
        if self.current_mode == "hour":
            self.lbl_mode_status.config(text="MODE: ADJUST HOUR", fg="#ffffff")
            self.lbl_hour.config(fg="#f1c40f", bg="#202123")
            self.lbl_minute.config(fg="#a0a0a2", bg="#2d2e30")
            self.canvas.itemconfig(self.hour_hand, fill="#f1c40f", width=5)
            self.canvas.itemconfig(self.minute_hand, fill="#404143", width=2)
        else:
            self.lbl_mode_status.config(text="MODE: ADJUST MINUTE", fg="#ffffff")
            self.lbl_hour.config(fg="#a0a0a2", bg="#2d2e30")
            self.lbl_minute.config(fg="#f1c40f", bg="#202123")
            self.canvas.itemconfig(self.hour_hand, fill="#404143", width=3)
            self.canvas.itemconfig(self.minute_hand, fill="#f1c40f", width=3)
            
        if self.period == "AM":
            self.btn_am.config(fg="#202123", bg="#f1c40f")
            self.btn_pm.config(fg="#ffffff", bg="#202123")
        else:
            self.btn_am.config(fg="#ffffff", bg="#202123")
            self.btn_pm.config(fg="#202123", bg="#f1c40f")
            
        self.canvas.tag_raise(self.center_pin)

    def calculate_angle(self, event):
        dx = event.x - 110
        dy = 110 - event.y  
        angle = math.degrees(math.atan2(dx, dy))
        if angle < 0: angle += 360
        return angle

    def process_click(self, event):
        self.is_dragging = True
        self.process_drag(event)

    def process_drag(self, event):
        if not self.is_dragging: return
        angle = self.calculate_angle(event)
        
        if self.current_mode == "hour":
            calculated_hour = int((angle + 15) // 30) % 12
            self.hours = 12 if calculated_hour == 0 else calculated_hour
        elif self.current_mode == "minute":
            self.minutes = int((angle + 3) // 6) % 60
            
        self.update_clock_hands()

    def process_release(self, event):
        self.is_dragging = False
        if self.current_mode == "hour":
            self.current_mode = "minute"
        else:
            self.current_mode = "hour"
        self.update_clock_hands()

    def confirm_selection(self):
        if self.callback:
            h24 = self.hours
            if self.period == "PM" and h24 < 12: h24 += 12
            if self.period == "AM" and h24 == 12: h24 = 0
            self.callback(f"{h24:02d}:{self.minutes:02d}")
        self.destroy()


class ModernTaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Management Dashboard")
        self.root.state("zoomed")  
        self.root.configure(bg="#202123")  
        
        self.bg_dark = "#202123"
        self.card_bg = "#2d2e30"
        self.text_white = "#ffffff"
        self.text_muted = "#a0a0a2"
        self.accent_gold = "#f1c40f"
        
        self.current_tab = "Dashboard"
        self.frames = {}  
        self.db_path = "modern_tasks.db"
        self.init_database()
        
        self.build_ui()
        self.switch_tab("Dashboard") 
        self.root.attributes('-fullscreen', True)
        self.root.bind("<Escape>", lambda event: self.root.attributes("-fullscreen", False))

    def init_database(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                assignee TEXT,
                start_date TEXT,
                end_date TEXT,
                start_time TEXT,
                end_time TEXT,
                status TEXT DEFAULT 'Upcoming'
            )
        """)
        conn.commit()
        conn.close()

    def build_ui(self):
        self.border_wrapper = tk.Frame(self.root, bg="#ffffff", padx=1, pady=1)
        self.border_wrapper.place(relx=0.02, rely=0.02, relwidth=0.96, relheight=0.96)

        self.main_card = tk.Frame(self.border_wrapper, bg=self.bg_dark, padx=20, pady=20)
        self.main_card.pack(fill="both", expand=True)
        
        header_frame = tk.Frame(self.main_card, bg=self.bg_dark)
        header_frame.pack(fill="x", pady=(0, 15))
        
        avatar_canvas = tk.Canvas(header_frame, width=42, height=42, bg=self.bg_dark, bd=0, highlightthickness=0)
        avatar_canvas.pack(side="left")
        avatar_canvas.create_oval(2, 2, 40, 40, fill=self.accent_gold, outline="")
        avatar_canvas.create_text(21, 21, text="GS", fill="#202123", font=("Arial", 11, "bold"))
        
        title_block = tk.Frame(header_frame, bg=self.bg_dark)
        title_block.pack(side="left", padx=12)
        
        self.lbl_main_title = tk.Label(title_block, text="Dashboard", fg=self.text_white, bg=self.bg_dark, font=("Arial", 15, "bold"))
        self.lbl_main_title.pack(side="left")
        
        self.tabs_frame = tk.Frame(self.main_card, bg=self.bg_dark)
        self.tabs_frame.pack(fill="x", pady=(0, 10))
        
        self.tab_buttons = {}
        for tab_name in ["Dashboard", "Tasks", "Settings", "Help"]:
            btn = tk.Button(self.tabs_frame, text=tab_name, fg=self.text_muted, bg=self.bg_dark, activebackground=self.bg_dark,
                            activeforeground=self.text_white, font=("Arial", 10, "bold"), relief="flat", bd=0, cursor="hand2")
            btn.pack(side="left", padx=(0, 20))
            btn.bind("<Button-1>", lambda e, name=tab_name: self.switch_tab(name))
            self.tab_buttons[tab_name] = btn
            
        div_line = tk.Frame(self.main_card, height=1, bg="#2f3032")
        div_line.pack(fill="x", pady=(0, 15))

        self.view_container = tk.Frame(self.main_card, bg=self.bg_dark)
        self.view_container.pack(fill="both", expand=True)

        self.context_menu = tk.Menu(self.root, tearoff=0, bg=self.card_bg, fg=self.text_white, 
                                    activebackground="#3d3e40", activeforeground=self.text_white, font=("Arial", 10))
        self.context_menu.add_command(label="📝  Edit Task", command=self.edit_selected_task)
        self.context_menu.add_command(label="🗑️  Delete Task", command=self.delete_selected_task)
        
        self.right_clicked_task_id = None
        self.previous_row_reset_callback = None   

        self.build_dashboard_view()
        self.build_tasks_view()
        self.build_settings_view()
        self.build_help_view()

    def switch_tab(self, target_name):
        self.current_tab = target_name
        self.lbl_main_title.config(text=target_name)
        
        for name, btn in self.tab_buttons.items():
            if name == target_name:
                btn.config(fg=self.text_white, font=("Arial", 10, "bold underline"))
            else:
                btn.config(fg=self.text_muted, font=("Arial", 10, "bold"))
                
        for frame in self.frames.values():
            frame.pack_forget()
            
        self.frames[target_name].pack(fill="both", expand=True)
        if target_name == "Tasks":
            self.refresh_task_list()

    def build_dashboard_view(self):
        f = tk.Frame(self.view_container, bg=self.bg_dark)
        self.frames["Dashboard"] = f
        
        lbl = tk.Label(f, text="Overview Matrix Statistics", fg=self.text_white, bg=self.bg_dark, font=("Arial", 12, "bold"))
        lbl.pack(anchor="w", pady=(0, 15))
        
        metrics_row = tk.Frame(f, bg=self.bg_dark)
        metrics_row.pack(fill="x")
        
        for title, value in [("Active Workspaces", "4"), ("Total Queued Tasks", "12"), ("System Engine Stability", "99.8%")]:
            card = tk.Frame(metrics_row, bg=self.card_bg, padx=15, pady=15, width=180, height=100)
            card.pack(side="left", padx=(0, 15))
            card.pack_propagate(False)
            
            t_lbl = tk.Label(card, text=title, fg=self.text_muted, bg=self.card_bg, font=("Arial", 9))
            t_lbl.pack(anchor="w")
            v_lbl = tk.Label(card, text=value, fg=self.accent_gold, bg=self.card_bg, font=("Arial", 16, "bold"), pady=5)
            v_lbl.pack(anchor="w")

    def build_tasks_view(self):
        f = tk.Frame(self.view_container, bg=self.bg_dark)
        self.frames["Tasks"] = f
        
        create_frame = tk.Frame(f, bg=self.bg_dark)
        create_frame.pack(fill="x", pady=(0, 15))
        
        self.ent_quick_add = tk.Entry(create_frame, bg=self.card_bg, fg=self.text_white, 
                                      insertbackground=self.text_white, font=("Arial", 10), relief="flat", bd=0, width=18)
        self.ent_quick_add.pack(side="left", fill="x", expand=True, padx=(0, 5), ipady=6)
        self.ent_quick_add.insert(0, "Enter task")
        self.ent_quick_add.bind("<FocusIn>", lambda e: self.ent_quick_add.delete(0, tk.END) if self.ent_quick_add.get() == "Enter task" else None)
        self.ent_quick_add.bind("<FocusOut>", lambda e: self.ent_quick_add.insert(0, "Enter task") if not self.ent_quick_add.get() else None)
        self.ent_quick_add.bind("<Return>", lambda e: self.quick_create_task())

        style = ttk.Style()
        style.theme_use('default')
        style.configure("Dark.TCombobox", fieldbackground=self.card_bg, background=self.card_bg, 
                        foreground=self.text_white, bordercolor=self.bg_dark, arrowcolor=self.text_white)
        
        self.assignees = ["Geenath", "Nalin", "Maduwantha"]
        self.cmb_assignee = ttk.Combobox(create_frame, values=self.assignees, state="readonly", style="Dark.TCombobox", width=12)
        self.cmb_assignee.set("Select Assignee")
        self.cmb_assignee.pack(side="left", padx=3, ipady=4)
        
        # --- NEW MATERIAL CALENDAR START ENTRY ROW ---
        tk.Label(create_frame, text="Start:", fg=self.text_muted, bg=self.bg_dark, font=("Arial", 8, "bold")).pack(side="left", padx=(3,0))
        self.selected_start_date = date.today().strftime("%Y-%m-%d")
        self.btn_start_date = tk.Button(create_frame, text=self.selected_start_date, fg=self.text_white, bg=self.card_bg,
                                        font=("Arial", 9), relief="flat", bd=0, cursor="hand2", width=11,
                                        command=lambda: MaterialDatePicker(self.root, self.selected_start_date, self.update_start_date_btn))
        self.btn_start_date.pack(side="left", padx=2, ipady=5)

        self.selected_start_time = "08:30"
        self.btn_start_time = tk.Button(create_frame, text="🕒 08:30 AM", fg=self.text_white, bg=self.card_bg,
                                         font=("Arial", 9), relief="flat", bd=0, cursor="hand2", width=10,
                                         command=lambda: AnalogClockPicker(self.root, self.selected_start_time, self.update_start_time_btn))
        self.btn_start_time.pack(side="left", padx=2, ipady=5)

        # --- NEW MATERIAL CALENDAR END ENTRY ROW ---
        tk.Label(create_frame, text="End:", fg=self.text_muted, bg=self.bg_dark, font=("Arial", 8, "bold")).pack(side="left", padx=(5,0))
        self.selected_end_date = date.today().strftime("%Y-%m-%d")
        self.btn_end_date = tk.Button(create_frame, text=self.selected_end_date, fg=self.text_white, bg=self.card_bg,
                                      font=("Arial", 9), relief="flat", bd=0, cursor="hand2", width=11,
                                      command=lambda: MaterialDatePicker(self.root, self.selected_end_date, self.update_end_date_btn))
        self.btn_end_date.pack(side="left", padx=2, ipady=5)

        self.selected_end_time = "17:00"
        self.btn_end_time = tk.Button(create_frame, text="🕒 05:00 PM", fg=self.text_white, bg=self.card_bg,
                                       font=("Arial", 9), relief="flat", bd=0, cursor="hand2", width=10,
                                       command=lambda: AnalogClockPicker(self.root, self.selected_end_time, self.update_end_time_btn))
        self.btn_end_time.pack(side="left", padx=2, ipady=5)

        self.btn_add_task = tk.Button(create_frame, text="＋", fg="#202123", bg=self.accent_gold, width=4,
                                      cursor="hand2", command=self.quick_create_task, relief="flat", bd=0)
        self.btn_add_task.pack(side="left", padx=4, ipady=3)

        self.btn_manual_refresh = tk.Button(create_frame, text="🔄 Refresh", fg=self.text_white, bg="#3d3e40", 
                                             font=("Arial", 9, "bold"), cursor="hand2", padx=8,
                                             command=self.refresh_task_list, relief="flat", bd=0)
        self.btn_manual_refresh.pack(side="left", padx=(2, 0), ipady=4)

        self.list_canvas = tk.Canvas(f, bg=self.bg_dark, bd=0, highlightthickness=0)
        self.list_canvas.pack(fill="both", expand=True)
        
        self.scrollable_list_frame = tk.Frame(self.list_canvas, bg=self.bg_dark)
        self.canvas_window = self.list_canvas.create_window((0, 0), window=self.scrollable_list_frame, anchor="nw")
        
        self.list_canvas.bind('<Configure>', lambda e: self.list_canvas.itemconfig(self.canvas_window, width=e.width))
        self.scrollable_list_frame.bind("<Configure>", lambda e: self.list_canvas.configure(scrollregion=self.list_canvas.bbox("all")))
        self.list_canvas.bind_all("<MouseWheel>", lambda e: self.list_canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

    def update_start_date_btn(self, date_str):
        self.selected_start_date = date_str
        self.btn_start_date.config(text=date_str)

    def update_end_date_btn(self, date_str):
        self.selected_end_date = date_str
        self.btn_end_date.config(text=date_str)

    def update_start_time_btn(self, time24_str):
        self.selected_start_time = time24_str
        dt = datetime.strptime(time24_str, "%H:%M")
        self.btn_start_time.config(text=f"🕒 {dt.strftime('%I:%M %p')}")

    def update_end_time_btn(self, time24_str):
        self.selected_end_time = time24_str
        dt = datetime.strptime(time24_str, "%H:%M")
        self.btn_end_time.config(text=f"🕒 {dt.strftime('%I:%M %p')}")

    def build_settings_view(self):
        f = tk.Frame(self.view_container, bg=self.bg_dark)
        self.frames["Settings"] = f
        
        lbl = tk.Label(f, text="App Parameters Configuration", fg=self.text_white, bg=self.bg_dark, font=("Arial", 12, "bold"))
        lbl.pack(anchor="w", pady=(0, 15))
        
        for setting_text in ["Enable Native Desktop Notifications", "Run Database Sync Pipelines On Launch", "Secure Local Sandbox Encryption Mode"]:
            cb_frame = tk.Frame(f, bg=self.bg_dark, pady=8)
            cb_frame.pack(fill="x")
            cb = tk.Checkbutton(cb_frame, bg=self.bg_dark, activebackground=self.bg_dark, bd=0, highlightthickness=0)
            cb.select()
            cb.pack(side="left", padx=(0, 10))
            t_lbl = tk.Label(cb_frame, text=setting_text, fg=self.text_white, bg=self.bg_dark, font=("Arial", 10))
            t_lbl.pack(side="left")

    def build_help_view(self):
        f = tk.Frame(self.view_container, bg=self.bg_dark)
        self.frames["Help"] = f
        
        lbl = tk.Label(f, text="Documentation Framework Support", fg=self.text_white, bg=self.bg_dark, font=("Arial", 12, "bold"))
        lbl.pack(anchor="w", pady=(0, 15))
        
        help_text = (
            "Welcome to your industrial workflow dashboard deck:\n\n"
            "• Operational Default Hours are set automatically from 08:30 AM to 05:00 PM.\n"
            "• Separate Start and End timelines keep production tracks accurate.\n"
            "• Custom Material Date Pickers replace default native OS widgets.\n"
            "• Right-click items anytime inside the list array to edit or drop individual rows."
        )
        txt = tk.Label(f, text=help_text, fg=self.text_muted, bg=self.bg_dark, font=("Arial", 10), justify="left", anchor="w")
        txt.pack(fill="x")

    def quick_create_task(self):
        title = self.ent_quick_add.get().strip()
        if not title or title == "Enter task": return
            
        assignee = self.cmb_assignee.get()
        if assignee == "Select Assignee": assignee = "Unassigned"

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO tasks (title, assignee, start_date, end_date, start_time, end_time, status) 
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (title, assignee, self.selected_start_date, self.selected_end_date, self.selected_start_time, self.selected_end_time, "Upcoming"))
        conn.commit()
        conn.close()
        
        self.ent_quick_add.delete(0, tk.END)
        self.ent_quick_add.insert(0, "Enter task")
        self.cmb_assignee.set("Select Assignee")
        
        # Reset selections
        self.selected_start_date = date.today().strftime("%Y-%m-%d")
        self.selected_end_date = date.today().strftime("%Y-%m-%d")
        self.selected_start_time = "08:30"
        self.selected_end_time = "17:00"
        self.btn_start_date.config(text=self.selected_start_date)
        self.btn_end_date.config(text=self.selected_end_date)
        self.btn_start_time.config(text="🕒 08:30 AM")
        self.btn_end_time.config(text="🕒 05:00 PM")
        
        self.root.focus_set()
        self.refresh_task_list()

    def refresh_task_list(self):
        if self.previous_row_reset_callback:
            self.previous_row_reset_callback = None
        self.right_clicked_task_id = None

        for widget in self.scrollable_list_frame.winfo_children():
            widget.destroy()
            
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, title, assignee, start_date, end_date, start_time, end_time, status FROM tasks ORDER BY id DESC")
        tasks = cursor.fetchall()
        conn.close()
        
        if not tasks:
            lbl_empty = tk.Label(self.scrollable_list_frame, text="No task items found inside active schema.", 
                                 fg=self.text_muted, bg=self.bg_dark, font=("Arial", 10, "italic"))
            lbl_empty.pack(pady=20, padx=15, anchor="w")
            return

        assignee_colors = {"Geenath": "#3498db", "Nalin": "#9b59b6", "Maduwantha": "#e67e22", "Unassigned": "#7f8c8d"}
        now = datetime.now()

        for task in tasks:
            t_id, t_title, t_assign, s_date, e_date, s_time, e_time, t_status = task
            current_assignee_bg = assignee_colors.get(t_assign, self.card_bg)
            
            try:
                task_end_datetime = datetime.strptime(f"{e_date} {e_time}", "%Y-%m-%d %H:%M")
                if t_status != "Completed" and now > task_end_datetime:
                    display_status = "LATE"
                    status_color = "#e74c3c"
                else:
                    display_status = t_status.upper()
                    status_color = self.accent_gold if display_status != "COMPLETED" else "#2ecc71"
            except Exception:
                display_status = t_status.upper()
                status_color = self.accent_gold

            row_frame = tk.Frame(self.scrollable_list_frame, bg=self.bg_dark, pady=10)
            row_frame.pack(fill="x", expand=True, padx=15)
            
            left_frame = tk.Frame(row_frame, bg=self.bg_dark)
            left_frame.pack(side="left", fill="x", expand=True)
            
            lbl_status = tk.Label(left_frame, text=f" [{display_status}] ", fg=status_color, bg=self.bg_dark, font=("Arial", 9, "bold"))
            lbl_status.pack(side="left", padx=(0, 10))
            
            lbl_task_title = tk.Label(left_frame, text=t_title, fg=self.text_white, bg=self.bg_dark, font=("Arial", 10, "bold"), anchor="w")
            lbl_task_title.pack(side="left", fill="x", expand=True)
            
            meta_frame = tk.Frame(row_frame, bg=self.bg_dark)
            meta_frame.pack(side="right", anchor="e")
            
            lbl_assignee = tk.Label(meta_frame, text=f"● {t_assign}", fg=self.text_white, bg=current_assignee_bg, font=("Arial", 8, "bold"), padx=10, pady=4)
            lbl_assignee.pack(side="right", padx=(10, 0))
            
            try:
                s_t_fmt = datetime.strptime(s_time, "%H:%M").strftime("%I:%M %p")
                e_t_fmt = datetime.strptime(e_time, "%H:%M").strftime("%I:%M %p")
            except Exception:
                s_t_fmt, e_t_fmt = s_time, e_time

            schedule_txt = f"🛫 {s_date} @ {s_t_fmt}\n🛬 {e_date} @ {e_t_fmt}"
            lbl_schedule = tk.Label(meta_frame, text=schedule_txt, fg=self.text_muted, bg=self.bg_dark, font=("Arial", 8), justify="right")
            lbl_schedule.pack(side="right", padx=5)
            
            bg_widgets = [row_frame, left_frame, lbl_status, lbl_task_title, meta_frame, lbl_schedule]
            fg_widgets = [lbl_status, lbl_task_title, lbl_assignee, lbl_schedule]

            right_click_handler = lambda e, idx=t_id, bg_w=bg_widgets, fg_w=fg_widgets, abg=current_assignee_bg, sc=status_color: self.show_row_context_menu_custom(e, idx, bg_w, fg_w, abg, sc)
            left_click_handler = lambda e, idx=t_id, bg_w=bg_widgets, fg_w=fg_widgets, abg=current_assignee_bg, sc=status_color: self.select_row_only_custom(idx, bg_w, fg_w, abg, sc)
            
            for w in bg_widgets + [lbl_assignee]:
                w.bind("<Button-1>", left_click_handler)
                w.bind("<Button-3>", right_click_handler)
                w.bind("<Button-2>", right_click_handler)
            
            border_line = tk.Frame(self.scrollable_list_frame, height=1, bg="#2f3032")
            border_line.pack(fill="x", padx=15)

    def select_row_only_custom(self, task_id, row_bg_widgets, row_fg_widgets, assignee_bg, orig_status_color):
        if self.previous_row_reset_callback: self.previous_row_reset_callback()
        self.right_clicked_task_id = task_id
        for w in row_bg_widgets:
            if w.winfo_exists(): w.config(bg="#ffffff")
        for w in row_fg_widgets:
            if w.winfo_exists():
                w.config(fg="#202123")
                if 'bg' in w.config(): w.config(bg="#ffffff")

        def reset_row_colors():
            for w in row_bg_widgets:
                if w.winfo_exists(): w.config(bg=self.bg_dark)
            for w in row_fg_widgets:
                if w.winfo_exists():
                    text = w.cget("text") if 'text' in w.config() else ""
                    if "●" in text: w.config(fg=self.text_white, bg=assignee_bg)
                    elif "[" in text: w.config(fg=orig_status_color, bg=self.bg_dark)
                    elif "🛫" in text or "🛬" in text: w.config(fg=self.text_muted, bg=self.bg_dark)
                    else: w.config(fg=self.text_white, bg=self.bg_dark)
        self.previous_row_reset_callback = reset_row_colors

    def show_row_context_menu_custom(self, event, task_id, row_bg_widgets, row_fg_widgets, assignee_bg, orig_status_color):
        if self.previous_row_reset_callback: self.previous_row_reset_callback()
        self.right_clicked_task_id = task_id  
        for w in row_bg_widgets: w.config(bg="#ffffff")
        for w in row_fg_widgets:
            w.config(fg="#202123")
            if 'bg' in w.config(): w.config(bg="#ffffff")

        def reset_row_colors():
            for w in row_bg_widgets:
                if w.winfo_exists(): w.config(bg=self.bg_dark)
            for w in row_fg_widgets:
                if w.winfo_exists():
                    text = w.cget("text") if 'text' in w.config() else ""
                    if "●" in text: w.config(fg=self.text_white, bg=assignee_bg)
                    elif "[" in text: w.config(fg=orig_status_color, bg=self.bg_dark)
                    elif "🛫" in text or "🛬" in text: w.config(fg=self.text_muted, bg=self.bg_dark)
                    else: w.config(fg=self.text_white, bg=self.bg_dark)

        self.previous_row_reset_callback = reset_row_colors
        self.context_menu.tk_popup(event.x_root, event.y_root)

    def delete_selected_task(self):
        if not self.right_clicked_task_id: return
        confirm = messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete this task permanently?")
        if confirm:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM tasks WHERE id = ?", (self.right_clicked_task_id,))
            conn.commit()
            conn.close()
            self.refresh_task_list()
        self.right_clicked_task_id = None

    def edit_selected_task(self):
        if not self.right_clicked_task_id: return
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT title, assignee, start_date, end_date, start_time, end_time FROM tasks WHERE id = ?", (self.right_clicked_task_id,))
        task = cursor.fetchone()
        conn.close()
        
        if not task: return
        c_title, c_assign, c_s_date, c_e_date, c_s_time, c_e_time = task

        edit_win = tk.Toplevel(self.root)
        edit_win.title("Edit Task Details")
        edit_win.geometry("450x420")  
        edit_win.configure(bg=self.bg_dark)
        edit_win.resizable(False, False)
        edit_win.transient(self.root)  
        edit_win.grab_set()

        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 225
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 210
        edit_win.geometry(f"+{x}+{y}")

        tk.Label(edit_win, text="Task Title:", fg=self.text_white, bg=self.bg_dark, font=("Arial", 10)).pack(anchor="w", padx=20, pady=(15, 2))
        ent_title = tk.Entry(edit_win, bg=self.card_bg, fg=self.text_white, insertbackground=self.text_white, font=("Arial", 10), relief="flat")
        ent_title.pack(fill="x", padx=20, ipady=4)
        ent_title.insert(0, c_title)

        tk.Label(edit_win, text="Assignee:", fg=self.text_white, bg=self.bg_dark, font=("Arial", 10)).pack(anchor="w", padx=20, pady=(10, 2))
        cmb_edit_assign = ttk.Combobox(edit_win, values=self.assignees, state="readonly", style="Dark.TCombobox")
        cmb_edit_assign.pack(fill="x", padx=20, ipady=2)
        cmb_edit_assign.set(c_assign)

        # --- START DATE & TIME ROW CONFIG (WITH MATERIAL DIALOG) ---
        start_row = tk.Frame(edit_win, bg=self.bg_dark)
        start_row.pack(fill="x", padx=20, pady=(12, 0))
        
        s_date_frame = tk.Frame(start_row, bg=self.bg_dark)
        s_date_frame.pack(side="left", fill="x", expand=True, padx=(0, 10))
        tk.Label(s_date_frame, text="Start Date:", fg=self.text_white, bg=self.bg_dark, font=("Arial", 9)).pack(anchor="w")
        
        self.edit_s_date = c_s_date
        btn_edit_s_date = tk.Button(s_date_frame, text=c_s_date, fg=self.text_white, bg=self.card_bg, font=("Arial", 9), relief="flat", bd=0)
        btn_edit_s_date.config(command=lambda: MaterialDatePicker(edit_win, self.edit_s_date, lambda d: [setattr(self, 'edit_s_date', d), btn_edit_s_date.config(text=d)]))
        btn_edit_s_date.pack(fill="x", ipady=4)

        s_time_frame = tk.Frame(start_row, bg=self.bg_dark)
        s_time_frame.pack(side="left", fill="x", expand=True)
        tk.Label(s_time_frame, text="Start Time:", fg=self.text_white, bg=self.bg_dark, font=("Arial", 9)).pack(anchor="w")
        self.edit_s_time = c_s_time
        init_s_dt = datetime.strptime(c_s_time, "%H:%M")
        btn_edit_s_time = tk.Button(s_time_frame, text=f"🕒 {init_s_dt.strftime('%I:%M %p')}", fg=self.text_white, bg=self.card_bg, font=("Arial", 9), relief="flat", bd=0)
        btn_edit_s_time.config(command=lambda: AnalogClockPicker(edit_win, self.edit_s_time, lambda t: [setattr(self, 'edit_s_time', t), btn_edit_s_time.config(text=f"🕒 {datetime.strptime(t, '%H:%M').strftime('%I:%M %p')}")] ))
        btn_edit_s_time.pack(fill="x", ipady=4)

        # --- END DATE & TIME ROW CONFIG (WITH MATERIAL DIALOG) ---
        end_row = tk.Frame(edit_win, bg=self.bg_dark)
        end_row.pack(fill="x", padx=20, pady=(12, 0))
        
        e_date_frame = tk.Frame(end_row, bg=self.bg_dark)
        e_date_frame.pack(side="left", fill="x", expand=True, padx=(0, 10))
        tk.Label(e_date_frame, text="End Date:", fg=self.text_white, bg=self.bg_dark, font=("Arial", 9)).pack(anchor="w")
        
        self.edit_e_date = c_e_date
        btn_edit_e_date = tk.Button(e_date_frame, text=c_e_date, fg=self.text_white, bg=self.card_bg, font=("Arial", 9), relief="flat", bd=0)
        btn_edit_e_date.config(command=lambda: MaterialDatePicker(edit_win, self.edit_e_date, lambda d: [setattr(self, 'edit_e_date', d), btn_edit_e_date.config(text=d)]))
        btn_edit_e_date.pack(fill="x", ipady=4)

        e_time_frame = tk.Frame(end_row, bg=self.bg_dark)
        e_time_frame.pack(side="left", fill="x", expand=True)
        tk.Label(e_time_frame, text="End Time:", fg=self.text_white, bg=self.bg_dark, font=("Arial", 9)).pack(anchor="w")
        self.edit_e_time = c_e_time
        init_e_dt = datetime.strptime(c_e_time, "%H:%M")
        btn_edit_e_time = tk.Button(e_time_frame, text=f"🕒 {init_e_dt.strftime('%I:%M %p')}", fg=self.text_white, bg=self.card_bg, font=("Arial", 9), relief="flat", bd=0)
        btn_edit_e_time.config(command=lambda: AnalogClockPicker(edit_win, self.edit_e_time, lambda t: [setattr(self, 'edit_e_time', t), btn_edit_e_time.config(text=f"🕒 {datetime.strptime(t, '%H:%M').strftime('%I:%M %p')}")] ))
        btn_edit_e_time.pack(fill="x", ipady=4)

        def save_modifications():
            new_title = ent_title.get().strip()
            new_assign = cmb_edit_assign.get()
            if not new_title:
                messagebox.showerror("Validation Error", "Task title cannot be blank.", parent=edit_win)
                return
                
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE tasks 
                SET title = ?, assignee = ?, start_date = ?, end_date = ?, start_time = ?, end_time = ? 
                WHERE id = ?
            """, (new_title, new_assign, self.edit_s_date, self.edit_e_date, self.edit_s_time, self.edit_e_time, self.right_clicked_task_id))
            conn.commit()
            conn.close()
            edit_win.destroy()
            self.refresh_task_list()

        btn_frame = tk.Frame(edit_win, bg=self.bg_dark)
        btn_frame.pack(fill="x", side="bottom", pady=20, padx=20)
        tk.Button(btn_frame, text="Save Changes", fg="#202123", bg=self.accent_gold, font=("Arial", 9, "bold"), relief="flat", padx=12, pady=4, command=save_modifications).pack(side="right")
        tk.Button(btn_frame, text="Cancel", fg=self.text_white, bg=self.card_bg, font=("Arial", 9), relief="flat", padx=12, pady=4, command=edit_win.destroy).pack(side="right", padx=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernTaskManagerApp(root)
    root.mainloop()
