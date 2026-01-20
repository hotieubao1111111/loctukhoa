import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import threading
import re
import sys
import glob
from datetime import datetime

class CP10DTU:
    def __init__(self, root):
        self.root = root
        self.root.title("CP10DTU PRO - Ultimate Text File Processor")
        self.root.geometry("900x800")
        self.root.resizable(True, True)
        
        # Configuration du thème sombre
        self.bg_color = "#1a1a2e"
        self.accent_color = "#16213e"
        self.button_color = "#0f3460"
        self.highlight_color = "#00d4ff"
        self.delete_color = "#ff4757"
        self.success_color = "#2ecc71"
        self.warning_color = "#f39c12"
        self.text_color = "#eaeaea"
        
        self.root.configure(bg=self.bg_color)
        
        # Variables
        self.file_path = tk.StringVar()
        self.search_keyword = tk.StringVar()
        self.delete_keyword = tk.StringVar()
        self.url_to_remove = tk.StringVar()
        self.output_path = ""
        self.selected_files = []
        
        self.create_widgets()
    
    def create_widgets(self):
        # Style personnalisé
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Custom.TButton", 
                       background=self.button_color,
                       foreground=self.text_color,
                       borderwidth=0,
                       focuscolor='none',
                       padding=10)
        style.map("Custom.TButton",
                 background=[('active', self.highlight_color)])
        
        # Titre principal
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=10)
        
        title_label = tk.Label(title_frame, 
                              text="CP10DTU PRO ULTIMATE",
                              font=("Consolas", 26, "bold"),
                              bg=self.bg_color,
                              fg=self.highlight_color)
        title_label.pack()
        
        subtitle_label = tk.Label(title_frame,
                                 text="Advanced Text File Processor - Merge, Filter & Clean",
                                 font=("Arial", 10),
                                 bg=self.bg_color,
                                 fg=self.text_color)
        subtitle_label.pack()
        
        # Conteneur principal avec notebook (onglets)
        notebook = ttk.Notebook(self.root)
        notebook.pack(padx=10, pady=10, fill="both", expand=True)
        
        # Tab 1: File Processing
        tab1 = tk.Frame(notebook, bg=self.bg_color)
        notebook.add(tab1, text="📁 FILE PROCESSING")
        
        # Tab 2: File Merging
        tab2 = tk.Frame(notebook, bg=self.bg_color)
        notebook.add(tab2, text="🔗 MERGE FILES")
        
        self.create_tab1(tab1)
        self.create_tab2(tab2)
    
    def create_tab1(self, parent):
        """Crée l'onglet de traitement de fichiers"""
        # Conteneur avec scrollbar
        container = tk.Frame(parent, bg=self.bg_color)
        container.pack(fill="both", expand=True)
        
        canvas = tk.Canvas(container, bg=self.bg_color, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.bg_color)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # SECTION 1: File Selection
        self.create_section(scrollable_frame, "📁 SELECT INPUT FILE (.txt)", 0)
        
        file_frame = tk.Frame(scrollable_frame, bg=self.accent_color)
        file_frame.grid(row=1, column=0, sticky="ew", padx=5, pady=5)
        file_frame.columnconfigure(0, weight=1)
        
        self.file_entry = tk.Entry(file_frame,
                                   textvariable=self.file_path,
                                   font=("Arial", 10),
                                   bg="#2a2a3e",
                                   fg=self.text_color,
                                   insertbackground=self.highlight_color,
                                   relief="flat",
                                   state="readonly")
        self.file_entry.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        browse_btn = tk.Button(file_frame,
                              text="BROWSE",
                              command=self.browse_file,
                              font=("Arial", 10, "bold"),
                              bg=self.button_color,
                              fg=self.text_color,
                              activebackground=self.highlight_color,
                              activeforeground="#000",
                              relief="flat",
                              cursor="hand2",
                              padx=20)
        browse_btn.grid(row=0, column=1, padx=10, pady=10)
        
        multi_file_btn = tk.Button(file_frame,
                                  text="SELECT MULTIPLE",
                                  command=self.browse_multiple_files,
                                  font=("Arial", 10, "bold"),
                                  bg=self.warning_color,
                                  fg="#000",
                                  activebackground="#f1c40f",
                                  activeforeground="#000",
                                  relief="flat",
                                  cursor="hand2",
                                  padx=20)
        multi_file_btn.grid(row=0, column=2, padx=10, pady=10)
        
        # Selected files counter
        self.files_counter = tk.Label(file_frame,
                                     text="No files selected",
                                     font=("Arial", 8),
                                     bg=self.accent_color,
                                     fg=self.highlight_color)
        self.files_counter.grid(row=1, column=0, columnspan=3, sticky="w", padx=10, pady=(0, 5))
        
        # SECTION 2: Search Keyword
        self.create_section(scrollable_frame, "🔍 SEARCH KEYWORD", 2)
        
        search_frame = tk.Frame(scrollable_frame, bg=self.accent_color)
        search_frame.grid(row=3, column=0, sticky="ew", padx=5, pady=5)
        search_frame.columnconfigure(0, weight=1)
        
        self.search_entry = tk.Entry(search_frame,
                                    textvariable=self.search_keyword,
                                    font=("Arial", 11),
                                    bg="#2a2a3e",
                                    fg=self.text_color,
                                    insertbackground=self.highlight_color,
                                    relief="flat")
        self.search_entry.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        self.find_btn = tk.Button(search_frame,
                                 text="FIND",
                                 command=self.find_keyword,
                                 font=("Arial", 10, "bold"),
                                 bg=self.highlight_color,
                                 fg="#000",
                                 activebackground="#00ffff",
                                 activeforeground="#000",
                                 relief="flat",
                                 cursor="hand2",
                                 padx=20)
        self.find_btn.grid(row=0, column=1, padx=10, pady=10)
        
        # SECTION 3: Delete Keyword
        self.create_section(scrollable_frame, "🗑️ DELETE LINES WITH KEYWORD", 4)
        
        delete_frame = tk.Frame(scrollable_frame, bg=self.accent_color)
        delete_frame.grid(row=5, column=0, sticky="ew", padx=5, pady=5)
        delete_frame.columnconfigure(0, weight=1)
        
        self.delete_entry = tk.Entry(delete_frame,
                                    textvariable=self.delete_keyword,
                                    font=("Arial", 11),
                                    bg="#2a2a3e",
                                    fg=self.text_color,
                                    insertbackground=self.highlight_color,
                                    relief="flat")
        self.delete_entry.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        self.delete_btn = tk.Button(delete_frame,
                                   text="DELETE",
                                   command=self.delete_keyword_func,
                                   font=("Arial", 10, "bold"),
                                   bg=self.delete_color,
                                   fg="#fff",
                                   activebackground="#ff6b81",
                                   activeforeground="#fff",
                                   relief="flat",
                                   cursor="hand2",
                                   padx=20)
        self.delete_btn.grid(row=0, column=1, padx=10, pady=10)
        
        # SECTION 4: Remove URL but keep credentials
        self.create_section(scrollable_frame, "✂️ REMOVE URL BUT KEEP USER:PASS", 6)
        
        url_frame = tk.Frame(scrollable_frame, bg=self.accent_color)
        url_frame.grid(row=7, column=0, sticky="ew", padx=5, pady=5)
        url_frame.columnconfigure(0, weight=1)
        
        guide_label = tk.Label(url_frame,
                              text="Format: url:username:password → username:password",
                              font=("Arial", 9),
                              bg=self.accent_color,
                              fg=self.highlight_color)
        guide_label.grid(row=0, column=0, columnspan=2, pady=(5, 0), sticky="w", padx=10)
        
        self.url_entry = tk.Entry(url_frame,
                                 textvariable=self.url_to_remove,
                                 font=("Arial", 11),
                                 bg="#2a2a3e",
                                 fg=self.text_color,
                                 insertbackground=self.highlight_color,
                                 relief="flat")
        self.url_entry.grid(row=1, column=0, padx=10, pady=10, sticky="ew")
        
        options_frame = tk.Frame(url_frame, bg=self.accent_color)
        options_frame.grid(row=2, column=0, columnspan=2, pady=(5, 10))
        
        self.exact_url_var = tk.BooleanVar(value=False)
        self.remove_all_urls_var = tk.BooleanVar(value=False)
        self.smart_url_handling = tk.BooleanVar(value=True)
        
        tk.Checkbutton(options_frame,
                      text="Exact URL Match",
                      variable=self.exact_url_var,
                      bg=self.accent_color,
                      fg=self.text_color,
                      activebackground=self.accent_color,
                      activeforeground=self.text_color,
                      selectcolor=self.bg_color,
                      command=self.toggle_exact_match).pack(side="left", padx=10)
        
        tk.Checkbutton(options_frame,
                      text="Remove ALL URLs (Keep only user:pass)",
                      variable=self.remove_all_urls_var,
                      bg=self.accent_color,
                      fg=self.text_color,
                      activebackground=self.accent_color,
                      activeforeground=self.text_color,
                      selectcolor=self.bg_color,
                      command=self.toggle_remove_all).pack(side="left", padx=10)
        
        tk.Checkbutton(options_frame,
                      text="Smart URL Handling",
                      variable=self.smart_url_handling,
                      bg=self.accent_color,
                      fg=self.highlight_color,
                      activebackground=self.accent_color,
                      activeforeground=self.highlight_color,
                      selectcolor=self.bg_color).pack(side="left", padx=10)
        
        url_button_frame = tk.Frame(url_frame, bg=self.accent_color)
        url_button_frame.grid(row=1, column=1, rowspan=2, padx=10)
        
        self.remove_url_btn = tk.Button(url_button_frame,
                                       text="REMOVE URL",
                                       command=self.remove_url_keep_credentials,
                                       font=("Arial", 10, "bold"),
                                       bg="#8b0000",
                                       fg="#fff",
                                       activebackground="#b22222",
                                       activeforeground="#fff",
                                       relief="flat",
                                       cursor="hand2",
                                       padx=20,
                                       pady=5)
        self.remove_url_btn.pack(pady=10)
        
        # SECTION 5: Quick Action - Remove All URLs
        self.create_section(scrollable_frame, "🚀 QUICK ACTIONS", 9)
        
        quick_frame = tk.Frame(scrollable_frame, bg=self.accent_color)
        quick_frame.grid(row=10, column=0, sticky="ew", padx=5, pady=5)
        quick_frame.columnconfigure(0, weight=1)
        quick_frame.columnconfigure(1, weight=1)
        
        self.remove_all_btn = tk.Button(quick_frame,
                                       text="REMOVE ALL URLs\n(Keep user:pass only)",
                                       command=self.remove_all_urls,
                                       font=("Arial", 10, "bold"),
                                       bg="#4b0082",
                                       fg="#fff",
                                       activebackground="#6a0dad",
                                       activeforeground="#fff",
                                       relief="flat",
                                       cursor="hand2",
                                       pady=8)
        self.remove_all_btn.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        
        self.remove_duplicates_btn = tk.Button(quick_frame,
                                             text="REMOVE DUPLICATES",
                                             command=self.remove_duplicates,
                                             font=("Arial", 10, "bold"),
                                             bg="#d35400",
                                             fg="#fff",
                                             activebackground="#e67e22",
                                             activeforeground="#fff",
                                             relief="flat",
                                             cursor="hand2",
                                             pady=8)
        self.remove_duplicates_btn.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        
        self.sort_btn = tk.Button(quick_frame,
                                 text="SORT LINES",
                                 command=self.sort_lines,
                                 font=("Arial", 10, "bold"),
                                 bg="#00695c",
                                 fg="#fff",
                                 activebackground="#00897b",
                                 activeforeground="#fff",
                                 relief="flat",
                                 cursor="hand2",
                                 pady=8)
        self.sort_btn.grid(row=1, column=0, padx=5, pady=5, sticky="ew")
        
        self.count_lines_btn = tk.Button(quick_frame,
                                        text="COUNT LINES",
                                        command=self.count_lines,
                                        font=("Arial", 10, "bold"),
                                        bg="#2c3e50",
                                        fg="#fff",
                                        activebackground="#34495e",
                                        activeforeground="#fff",
                                        relief="flat",
                                        cursor="hand2",
                                        pady=8)
        self.count_lines_btn.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
        
        # SECTION 6: Progress Bar
        self.create_section(scrollable_frame, "📊 PROGRESS", 12)
        
        progress_frame = tk.Frame(scrollable_frame, bg=self.accent_color)
        progress_frame.grid(row=13, column=0, sticky="ew", padx=5, pady=5)
        
        self.progress = ttk.Progressbar(progress_frame,
                                       mode='indeterminate',
                                       length=700)
        self.progress.pack(padx=10, pady=15)
        
        # Status Label
        self.status_label = tk.Label(scrollable_frame,
                                    text="Ready",
                                    font=("Arial", 9),
                                    bg=self.bg_color,
                                    fg=self.highlight_color)
        self.status_label.grid(row=14, column=0, pady=(5, 10))
        
        # Action Buttons
        button_frame = tk.Frame(scrollable_frame, bg=self.bg_color)
        button_frame.grid(row=15, column=0, pady=(10, 20), sticky="ew")
        
        self.open_folder_btn = tk.Button(button_frame,
                                        text="📂 OPEN OUTPUT FOLDER",
                                        command=self.open_output_folder,
                                        font=("Arial", 10, "bold"),
                                        bg=self.button_color,
                                        fg=self.text_color,
                                        activebackground=self.highlight_color,
                                        activeforeground="#000",
                                        relief="flat",
                                        cursor="hand2",
                                        state="disabled",
                                        pady=8)
        self.open_folder_btn.pack(side="left", padx=5, fill="x", expand=True)
        
        self.clear_all_btn = tk.Button(button_frame,
                                      text="🧹 CLEAR ALL",
                                      command=self.clear_all_fields,
                                      font=("Arial", 10, "bold"),
                                      bg="#333333",
                                      fg=self.text_color,
                                      activebackground="#555555",
                                      activeforeground="#fff",
                                      relief="flat",
                                      cursor="hand2",
                                      pady=8)
        self.clear_all_btn.pack(side="left", padx=5, fill="x", expand=True)
        
        self.preview_btn = tk.Button(button_frame,
                                    text="👁️ PREVIEW",
                                    command=self.preview_file,
                                    font=("Arial", 10, "bold"),
                                    bg="#8e44ad",
                                    fg="#fff",
                                    activebackground="#9b59b6",
                                    activeforeground="#fff",
                                    relief="flat",
                                    cursor="hand2",
                                    pady=8)
        self.preview_btn.pack(side="left", padx=5, fill="x", expand=True)
        
        scrollable_frame.columnconfigure(0, weight=1)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))
    
    def create_tab2(self, parent):
        """Crée l'onglet de fusion de fichiers"""
        # Conteneur principal
        container = tk.Frame(parent, bg=self.bg_color)
        container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title for merge tab
        merge_title = tk.Label(container,
                              text="MERGE MULTIPLE TEXT FILES",
                              font=("Arial", 14, "bold"),
                              bg=self.bg_color,
                              fg=self.highlight_color)
        merge_title.pack(pady=(0, 15))
        
        # Frame for file list
        list_frame = tk.Frame(container, bg=self.accent_color)
        list_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # File list label
        list_label = tk.Label(list_frame,
                             text="SELECTED FILES TO MERGE:",
                             font=("Arial", 10, "bold"),
                             bg=self.accent_color,
                             fg=self.text_color,
                             anchor="w")
        list_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Scrollable text area for file list
        self.file_list_text = scrolledtext.ScrolledText(list_frame,
                                                       height=10,
                                                       font=("Courier", 9),
                                                       bg="#2a2a3e",
                                                       fg=self.text_color,
                                                       insertbackground=self.highlight_color,
                                                       relief="flat")
        self.file_list_text.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.file_list_text.config(state="disabled")
        
        # Button frame for merge operations
        merge_button_frame = tk.Frame(container, bg=self.bg_color)
        merge_button_frame.pack(fill="x", pady=10)
        
        # Selection buttons
        select_buttons_frame = tk.Frame(merge_button_frame, bg=self.bg_color)
        select_buttons_frame.pack(fill="x", pady=5)
        
        tk.Button(select_buttons_frame,
                 text="SELECT FILES",
                 command=self.select_files_for_merge,
                 font=("Arial", 10, "bold"),
                 bg=self.button_color,
                 fg=self.text_color,
                 activebackground=self.highlight_color,
                 activeforeground="#000",
                 relief="flat",
                 cursor="hand2",
                 padx=20,
                 pady=8).pack(side="left", padx=5)
        
        tk.Button(select_buttons_frame,
                 text="SELECT FOLDER (ALL TXT)",
                 command=self.select_folder_for_merge,
                 font=("Arial", 10, "bold"),
                 bg=self.warning_color,
                 fg="#000",
                 activebackground="#f1c40f",
                 activeforeground="#000",
                 relief="flat",
                 cursor="hand2",
                 padx=20,
                 pady=8).pack(side="left", padx=5)
        
        tk.Button(select_buttons_frame,
                 text="CLEAR LIST",
                 command=self.clear_merge_list,
                 font=("Arial", 10, "bold"),
                 bg="#7f8c8d",
                 fg="#fff",
                 activebackground="#95a5a6",
                 activeforeground="#fff",
                 relief="flat",
                 cursor="hand2",
                 padx=20,
                 pady=8).pack(side="left", padx=5)
        
        # Merge options frame
        options_frame = tk.Frame(merge_button_frame, bg=self.accent_color)
        options_frame.pack(fill="x", pady=10, padx=5)
        
        tk.Label(options_frame,
                text="MERGE OPTIONS:",
                font=("Arial", 9, "bold"),
                bg=self.accent_color,
                fg=self.text_color).pack(anchor="w", padx=10, pady=(10, 5))
        
        # Options checkboxes
        options_subframe = tk.Frame(options_frame, bg=self.accent_color)
        options_subframe.pack(fill="x", padx=10, pady=5)
        
        self.merge_remove_duplicates = tk.BooleanVar(value=True)
        self.merge_sort_lines = tk.BooleanVar(value=False)
        self.merge_remove_empty = tk.BooleanVar(value=True)
        
        tk.Checkbutton(options_subframe,
                      text="Remove Duplicates",
                      variable=self.merge_remove_duplicates,
                      bg=self.accent_color,
                      fg=self.text_color,
                      activebackground=self.accent_color,
                      activeforeground=self.text_color,
                      selectcolor=self.bg_color).pack(side="left", padx=20)
        
        tk.Checkbutton(options_subframe,
                      text="Sort Lines Alphabetically",
                      variable=self.merge_sort_lines,
                      bg=self.accent_color,
                      fg=self.text_color,
                      activebackground=self.accent_color,
                      activeforeground=self.text_color,
                      selectcolor=self.bg_color).pack(side="left", padx=20)
        
        tk.Checkbutton(options_subframe,
                      text="Remove Empty Lines",
                      variable=self.merge_remove_empty,
                      bg=self.accent_color,
                      fg=self.text_color,
                      activebackground=self.accent_color,
                      activeforeground=self.text_color,
                      selectcolor=self.bg_color).pack(side="left", padx=20)
        
        # Merge button
        merge_action_frame = tk.Frame(merge_button_frame, bg=self.bg_color)
        merge_action_frame.pack(fill="x", pady=10)
        
        self.merge_btn = tk.Button(merge_action_frame,
                                  text="🚀 MERGE SELECTED FILES",
                                  command=self.merge_files,
                                  font=("Arial", 12, "bold"),
                                  bg=self.success_color,
                                  fg="#fff",
                                  activebackground="#27ae60",
                                  activeforeground="#fff",
                                  relief="flat",
                                  cursor="hand2",
                                  pady=12)
        self.merge_btn.pack(fill="x", padx=5)
        
        # Status for merge tab
        self.merge_status_label = tk.Label(container,
                                          text="Ready to merge files",
                                          font=("Arial", 9),
                                          bg=self.bg_color,
                                          fg=self.highlight_color)
        self.merge_status_label.pack(pady=(10, 0))
        
        # Statistics frame
        stats_frame = tk.Frame(container, bg=self.accent_color)
        stats_frame.pack(fill="x", pady=10, padx=5)
        
        self.merge_stats_label = tk.Label(stats_frame,
                                         text="Files: 0 | Total Lines: 0",
                                         font=("Arial", 9),
                                         bg=self.accent_color,
                                         fg=self.text_color)
        self.merge_stats_label.pack(padx=10, pady=10)
    
    def create_section(self, parent, title, row):
        """Crée une section avec un titre stylisé"""
        label = tk.Label(parent,
                        text=title,
                        font=("Arial", 11, "bold"),
                        bg=self.bg_color,
                        fg=self.highlight_color,
                        anchor="w")
        label.grid(row=row, column=0, sticky="ew", padx=5, pady=(15, 5))
    
    def toggle_exact_match(self):
        """Toggle cho remove all URLs khi exact match được chọn"""
        if self.exact_url_var.get():
            self.remove_all_urls_var.set(False)
    
    def toggle_remove_all(self):
        """Toggle cho exact match khi remove all được chọn"""
        if self.remove_all_urls_var.get():
            self.exact_url_var.set(False)
            self.url_to_remove.set("")
    
    def browse_file(self):
        """Ouvre un dialogue pour sélectionner un fichier"""
        filename = filedialog.askopenfilename(
            title="Select a text file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if filename:
            self.file_path.set(filename)
            self.selected_files = [filename]
            self.update_file_counter()
            self.update_status(f"File loaded: {os.path.basename(filename)}")
    
    def browse_multiple_files(self):
        """Sélectionne plusieurs fichiers"""
        files = filedialog.askopenfilenames(
            title="Select multiple text files",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if files:
            self.selected_files = list(files)
            if len(self.selected_files) == 1:
                self.file_path.set(self.selected_files[0])
            else:
                self.file_path.set(f"{len(self.selected_files)} files selected")
            self.update_file_counter()
            self.update_status(f"Loaded {len(self.selected_files)} files")
    
    def update_file_counter(self):
        """Met à jour le compteur de fichiers"""
        count = len(self.selected_files)
        if count == 0:
            self.files_counter.config(text="No files selected")
        elif count == 1:
            self.files_counter.config(text=f"1 file selected: {os.path.basename(self.selected_files[0])}")
        else:
            total_size = sum(os.path.getsize(f) for f in self.selected_files) / 1024
            self.files_counter.config(text=f"{count} files selected | Total: {total_size:.1f} KB")
    
    def select_files_for_merge(self):
        """Sélectionne des fichiers pour la fusion"""
        files = filedialog.askopenfilenames(
            title="Select files to merge",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if files:
            self.selected_files = list(files)
            self.update_merge_file_list()
    
    def select_folder_for_merge(self):
        """Sélectionne un dossier et ajoute tous les fichiers TXT"""
        folder = filedialog.askdirectory(title="Select folder containing text files")
        if folder:
            txt_files = glob.glob(os.path.join(folder, "*.txt"))
            if txt_files:
                self.selected_files = txt_files
                self.update_merge_file_list()
            else:
                messagebox.showwarning("No Files", "No .txt files found in the selected folder.")
    
    def update_merge_file_list(self):
        """Met à jour la liste des fichiers dans l'onglet fusion"""
        self.file_list_text.config(state="normal")
        self.file_list_text.delete(1.0, tk.END)
        
        total_lines = 0
        for i, filepath in enumerate(self.selected_files, 1):
            filename = os.path.basename(filepath)
            try:
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = len(f.readlines())
                    total_lines += lines
                self.file_list_text.insert(tk.END, f"{i:3d}. {filename:<50} [{lines:,} lines]\n")
            except:
                self.file_list_text.insert(tk.END, f"{i:3d}. {filename:<50} [ERROR reading]\n")
        
        self.file_list_text.config(state="disabled")
        self.merge_stats_label.config(text=f"Files: {len(self.selected_files):,} | Total Lines: {total_lines:,}")
        self.update_merge_status(f"Loaded {len(self.selected_files)} files with {total_lines:,} total lines")
    
    def clear_merge_list(self):
        """Efface la liste des fichiers à fusionner"""
        self.selected_files = []
        self.file_list_text.config(state="normal")
        self.file_list_text.delete(1.0, tk.END)
        self.file_list_text.config(state="disabled")
        self.merge_stats_label.config(text="Files: 0 | Total Lines: 0")
        self.update_merge_status("File list cleared")
    
    def find_keyword(self):
        """Recherche les lignes contenant le mot-clé"""
        if not self.selected_files:
            messagebox.showerror("Error", "Please select files first!")
            return
        
        if not self.search_keyword.get():
            messagebox.showerror("Error", "Please enter a keyword to search!")
            return
        
        thread = threading.Thread(target=self._process_find)
        thread.start()
    
    def _process_find(self):
        """Traite la recherche de mots-clés"""
        self.toggle_buttons(False)
        self.progress.start(10)
        self.update_status("Searching for keyword...")
        
        try:
            keyword = self.search_keyword.get().strip()
            all_results = []
            
            for input_file in self.selected_files:
                with open(input_file, 'r', encoding='utf-8', errors='ignore') as infile:
                    for line in infile:
                        if keyword.lower() in line.lower():
                            all_results.append(line.strip())
            
            if all_results:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                output_dir = os.path.dirname(self.selected_files[0])
                output_file = os.path.join(output_dir, f"found_{keyword}_{timestamp}.txt")
                
                with open(output_file, 'w', encoding='utf-8') as outfile:
                    outfile.write("\n".join(all_results))
                
                self.output_path = output_file
                messagebox.showinfo("Success", 
                                  f"✓ Found {len(all_results):,} lines!\n"
                                  f"✓ Processed {len(self.selected_files)} files\n\n"
                                  f"File saved as: {os.path.basename(output_file)}")
                self.update_status(f"Found {len(all_results):,} lines across {len(self.selected_files)} files")
            else:
                messagebox.showinfo("No Results", "No lines found containing the keyword.")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status("Error occurred")
        
        finally:
            self.progress.stop()
            self.toggle_buttons(True)
            self.open_folder_btn.config(state="normal")
    
    def delete_keyword_func(self):
        """Supprime les lignes contenant le mot-clé"""
        if not self.selected_files:
            messagebox.showerror("Error", "Please select files first!")
            return
        
        if not self.delete_keyword.get():
            messagebox.showerror("Error", "Please enter a keyword to delete!")
            return
        
        thread = threading.Thread(target=self._process_delete)
        thread.start()
    
    def _process_delete(self):
        """Traite la suppression de lignes"""
        self.toggle_buttons(False)
        self.progress.start(10)
        self.update_status("Deleting lines with keyword...")
        
        try:
            keyword = self.delete_keyword.get().strip()
            files_processed = 0
            total_lines_removed = 0
            
            for input_file in self.selected_files:
                output_file = os.path.join(os.path.dirname(input_file), 
                                          f"cleaned_{os.path.basename(input_file)}")
                
                lines_removed = 0
                lines_total = 0
                
                with open(input_file, 'r', encoding='utf-8', errors='ignore') as infile:
                    with open(output_file, 'w', encoding='utf-8') as outfile:
                        for line in infile:
                            lines_total += 1
                            if keyword.lower() not in line.lower():
                                outfile.write(line)
                            else:
                                lines_removed += 1
                
                total_lines_removed += lines_removed
                files_processed += 1
            
            self.output_path = os.path.dirname(self.selected_files[0])
            messagebox.showinfo("Success", 
                              f"✓ Processed {files_processed} files\n"
                              f"✓ Removed {total_lines_removed:,} total lines\n\n"
                              f"Files saved with 'cleaned_' prefix")
            self.update_status(f"Removed {total_lines_removed:,} lines from {files_processed} files")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status("Error occurred")
        
        finally:
            self.progress.stop()
            self.toggle_buttons(True)
            self.open_folder_btn.config(state="normal")
    
    def remove_url_keep_credentials(self):
        """Xóa URL cụ thể nhưng giữ lại username:password"""
        if not self.selected_files:
            messagebox.showerror("Error", "Please select files first!")
            return
        
        if not self.remove_all_urls_var.get() and not self.url_to_remove.get():
            messagebox.showerror("Error", "Please enter a URL to remove or select 'Remove ALL URLs'!")
            return
        
        thread = threading.Thread(target=self._process_remove_url_keep_credentials)
        thread.start()
    
    def _process_remove_url_keep_credentials(self):
        """Xử lý xóa URL nhưng giữ user:pass"""
        self.toggle_buttons(False)
        self.progress.start(10)
        
        try:
            remove_all = self.remove_all_urls_var.get()
            exact_match = self.exact_url_var.get()
            smart_handling = self.smart_url_handling.get()
            
            if remove_all:
                self.update_status("Removing ALL URLs, keeping user:pass only...")
                url_to_remove = ""
                prefix = "credentials_only"
            else:
                url_to_remove = self.url_to_remove.get().strip()
                self.update_status(f"Removing URL: {url_to_remove}")
                url_safe = re.sub(r'[^\w\-_\. ]', '_', url_to_remove[:30])
                prefix = f"removed_{url_safe}"
            
            files_processed = 0
            total_lines_changed = 0
            
            for input_file in self.selected_files:
                output_file = os.path.join(os.path.dirname(input_file), 
                                          f"{prefix}_{os.path.basename(input_file)}")
                
                lines_processed = 0
                lines_changed = 0
                url_variations = []
                
                if smart_handling and url_to_remove:
                    url_variations = self._generate_url_variations(url_to_remove)
                
                with open(input_file, 'r', encoding='utf-8', errors='ignore') as infile:
                    with open(output_file, 'w', encoding='utf-8') as outfile:
                        for line in infile:
                            lines_processed += 1
                            line = line.strip()
                            
                            if not line:
                                outfile.write("\n")
                                continue
                            
                            first_colon = line.find(':')
                            if first_colon == -1:
                                outfile.write(f"{line}\n")
                                continue
                            
                            second_colon = line.find(':', first_colon + 1)
                            if second_colon == -1:
                                outfile.write(f"{line}\n")
                                continue
                            
                            url_part = line[:first_colon]
                            credentials = line[first_colon + 1:]
                            
                            if remove_all:
                                outfile.write(f"{credentials}\n")
                                lines_changed += 1
                            else:
                                url_matches = False
                                
                                if exact_match:
                                    if url_part == url_to_remove:
                                        url_matches = True
                                else:
                                    if smart_handling:
                                        for url_variant in url_variations:
                                            if url_variant in url_part or url_part in url_variant:
                                                url_matches = True
                                                break
                                    else:
                                        if url_to_remove in url_part or url_part in url_to_remove:
                                            url_matches = True
                                
                                if url_matches:
                                    outfile.write(f"{credentials}\n")
                                    lines_changed += 1
                                else:
                                    outfile.write(f"{line}\n")
                
                total_lines_changed += lines_changed
                files_processed += 1
            
            self.output_path = os.path.dirname(self.selected_files[0])
            messagebox.showinfo("Success", 
                              f"✓ Processed {files_processed} files\n"
                              f"✓ Changed {total_lines_changed:,} total lines\n\n"
                              f"Files saved with '{prefix}_' prefix")
            self.update_status(f"Changed {total_lines_changed:,} lines in {files_processed} files")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status("Error occurred")
        
        finally:
            self.progress.stop()
            self.toggle_buttons(True)
            self.open_folder_btn.config(state="normal")
    
    def _generate_url_variations(self, url):
        """Tạo các biến thể URL thông minh để khớp"""
        variations = []
        variations.append(url)
        
        if url.startswith('http://'):
            variations.append(url[7:])
            variations.append('//' + url[7:])
        elif url.startswith('https://'):
            variations.append(url[8:])
            variations.append('//' + url[8:])
        
        if not url.startswith(('http://', 'https://')):
            variations.append('http://' + url)
            variations.append('https://' + url)
            if url.startswith('//'):
                variations.append('http:' + url)
                variations.append('https:' + url)
            else:
                variations.append('//' + url)
        
        if 'www.' in url:
            variations.append(url.replace('www.', ''))
        
        if not url.startswith('www.') and '://' in url:
            parts = url.split('://')
            variations.append(parts[0] + '://www.' + parts[1])
        
        if url.endswith('/'):
            variations.append(url[:-1])
        
        if not url.endswith('/'):
            variations.append(url + '/')
        
        return list(set(variations))
    
    def remove_all_urls(self):
        """Xóa tất cả URL, chỉ giữ lại username:password"""
        self.remove_all_urls_var.set(True)
        self.exact_url_var.set(False)
        self.url_to_remove.set("")
        self.remove_url_keep_credentials()
    
    def remove_duplicates(self):
        """Supprime les doublons des fichiers"""
        if not self.selected_files:
            messagebox.showerror("Error", "Please select files first!")
            return
        
        thread = threading.Thread(target=self._process_remove_duplicates)
        thread.start()
    
    def _process_remove_duplicates(self):
        """Traite la suppression des doublons"""
        self.toggle_buttons(False)
        self.progress.start(10)
        self.update_status("Removing duplicates...")
        
        try:
            files_processed = 0
            total_duplicates_removed = 0
            
            for input_file in self.selected_files:
                output_file = os.path.join(os.path.dirname(input_file), 
                                          f"deduplicated_{os.path.basename(input_file)}")
                
                lines_seen = set()
                unique_lines = []
                duplicates = 0
                
                with open(input_file, 'r', encoding='utf-8', errors='ignore') as infile:
                    for line in infile:
                        line_stripped = line.strip()
                        if line_stripped and line_stripped not in lines_seen:
                            lines_seen.add(line_stripped)
                            unique_lines.append(line)
                        elif line_stripped:
                            duplicates += 1
                
                with open(output_file, 'w', encoding='utf-8') as outfile:
                    outfile.writelines(unique_lines)
                
                total_duplicates_removed += duplicates
                files_processed += 1
            
            self.output_path = os.path.dirname(self.selected_files[0])
            messagebox.showinfo("Success", 
                              f"✓ Processed {files_processed} files\n"
                              f"✓ Removed {total_duplicates_removed:,} duplicates\n\n"
                              f"Files saved with 'deduplicated_' prefix")
            self.update_status(f"Removed {total_duplicates_removed:,} duplicates from {files_processed} files")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status("Error occurred")
        
        finally:
            self.progress.stop()
            self.toggle_buttons(True)
            self.open_folder_btn.config(state="normal")
    
    def sort_lines(self):
        """Trie les lignes des fichiers"""
        if not self.selected_files:
            messagebox.showerror("Error", "Please select files first!")
            return
        
        thread = threading.Thread(target=self._process_sort_lines)
        thread.start()
    
    def _process_sort_lines(self):
        """Traite le tri des lignes"""
        self.toggle_buttons(False)
        self.progress.start(10)
        self.update_status("Sorting lines...")
        
        try:
            files_processed = 0
            
            for input_file in self.selected_files:
                output_file = os.path.join(os.path.dirname(input_file), 
                                          f"sorted_{os.path.basename(input_file)}")
                
                with open(input_file, 'r', encoding='utf-8', errors='ignore') as infile:
                    lines = infile.readlines()
                
                lines = [line.strip() for line in lines if line.strip()]
                lines.sort()
                
                with open(output_file, 'w', encoding='utf-8') as outfile:
                    outfile.write("\n".join(lines))
                
                files_processed += 1
            
            self.output_path = os.path.dirname(self.selected_files[0])
            messagebox.showinfo("Success", 
                              f"✓ Sorted {files_processed} files\n\n"
                              f"Files saved with 'sorted_' prefix")
            self.update_status(f"Sorted {files_processed} files")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status("Error occurred")
        
        finally:
            self.progress.stop()
            self.toggle_buttons(True)
            self.open_folder_btn.config(state="normal")
    
    def count_lines(self):
        """Compte les lignes des fichiers"""
        if not self.selected_files:
            messagebox.showerror("Error", "Please select files first!")
            return
        
        thread = threading.Thread(target=self._process_count_lines)
        thread.start()
    
    def _process_count_lines(self):
        """Traite le comptage des lignes"""
        self.toggle_buttons(False)
        self.progress.start(10)
        self.update_status("Counting lines...")
        
        try:
            total_lines = 0
            total_files = len(self.selected_files)
            
            for input_file in self.selected_files:
                with open(input_file, 'r', encoding='utf-8', errors='ignore') as infile:
                    lines = infile.readlines()
                    total_lines += len(lines)
            
            messagebox.showinfo("Statistics", 
                              f"📊 FILE STATISTICS\n\n"
                              f"Total files: {total_files:,}\n"
                              f"Total lines: {total_lines:,}\n"
                              f"Average per file: {total_lines//total_files if total_files > 0 else 0:,}")
            self.update_status(f"Counted {total_lines:,} lines in {total_files} files")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status("Error occurred")
        
        finally:
            self.progress.stop()
            self.toggle_buttons(True)
    
    def merge_files(self):
        """Fusionne les fichiers sélectionnés"""
        if not self.selected_files or len(self.selected_files) < 2:
            messagebox.showerror("Error", "Please select at least 2 files to merge!")
            return
        
        thread = threading.Thread(target=self._process_merge_files)
        thread.start()
    
    def _process_merge_files(self):
        """Traite la fusion des fichiers"""
        self.toggle_buttons(False)
        self.progress.start(10)
        self.update_merge_status("Merging files...")
        
        try:
            all_lines = set() if self.merge_remove_duplicates.get() else []
            total_files = len(self.selected_files)
            
            for i, input_file in enumerate(self.selected_files, 1):
                self.update_merge_status(f"Reading file {i}/{total_files}: {os.path.basename(input_file)}")
                
                with open(input_file, 'r', encoding='utf-8', errors='ignore') as infile:
                    file_lines = infile.readlines()
                    
                    for line in file_lines:
                        line_stripped = line.strip()
                        
                        if self.merge_remove_empty.get() and not line_stripped:
                            continue
                        
                        if self.merge_remove_duplicates.get():
                            if line_stripped:
                                all_lines.add(line_stripped)
                        else:
                            all_lines.append(line_stripped)
            
            # Convert set to list if needed
            if self.merge_remove_duplicates.get():
                all_lines = list(all_lines)
            
            # Sort if needed
            if self.merge_sort_lines.get():
                all_lines.sort()
            
            # Create output filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_dir = os.path.dirname(self.selected_files[0])
            output_file = os.path.join(output_dir, f"merged_{timestamp}.txt")
            
            # Write output
            with open(output_file, 'w', encoding='utf-8') as outfile:
                outfile.write("\n".join(all_lines))
            
            self.output_path = output_file
            
            # Statistics
            duplicates_removed = 0
            if self.merge_remove_duplicates.get():
                # Estimate duplicates (not exact but close enough)
                total_read = sum(1 for f in self.selected_files for _ in open(f, 'r', encoding='utf-8', errors='ignore'))
                duplicates_removed = total_read - len(all_lines)
            
            messagebox.showinfo("Merge Complete", 
                              f"✅ MERGE SUCCESSFUL!\n\n"
                              f"📁 Files merged: {total_files:,}\n"
                              f"📝 Total lines: {len(all_lines):,}\n"
                              f"🗑️  Duplicates removed: {duplicates_removed:,}\n"
                              f"💾 Saved as: {os.path.basename(output_file)}\n"
                              f"📂 Location: {output_dir}")
            
            self.update_merge_status(f"Merged {total_files} files into {len(all_lines):,} lines")
            self.open_folder_btn.config(state="normal")
        
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during merge:\n{str(e)}")
            self.update_merge_status("Error occurred")
        
        finally:
            self.progress.stop()
            self.toggle_buttons(True)
    
    def preview_file(self):
        """Aperçu du fichier sélectionné"""
        if not self.selected_files:
            messagebox.showerror("Error", "Please select a file first!")
            return
        
        # Utiliser le premier fichier pour l'aperçu
        preview_file = self.selected_files[0]
        
        try:
            with open(preview_file, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()[:100]  # Premières 100 lignes seulement
            
            preview_window = tk.Toplevel(self.root)
            preview_window.title(f"Preview: {os.path.basename(preview_file)}")
            preview_window.geometry("800x600")
            preview_window.configure(bg=self.bg_color)
            
            # Titre
            title_label = tk.Label(preview_window,
                                  text=f"Preview: {os.path.basename(preview_file)}",
                                  font=("Arial", 12, "bold"),
                                  bg=self.bg_color,
                                  fg=self.highlight_color)
            title_label.pack(pady=10)
            
            # Zone de texte avec scroll
            text_widget = scrolledtext.ScrolledText(preview_window,
                                                   width=100,
                                                   height=30,
                                                   font=("Courier", 9),
                                                   bg="#2a2a3e",
                                                   fg=self.text_color)
            text_widget.pack(padx=10, pady=10, fill="both", expand=True)
            
            # Ajouter les lignes
            for i, line in enumerate(lines, 1):
                text_widget.insert(tk.END, f"{i:6d}: {line}")
            
            text_widget.config(state="disabled")
            
            # Statut
            total_lines = sum(1 for _ in open(preview_file, 'r', encoding='utf-8', errors='ignore'))
            status_label = tk.Label(preview_window,
                                   text=f"Showing first {len(lines)} of {total_lines:,} total lines",
                                   font=("Arial", 9),
                                   bg=self.bg_color,
                                   fg=self.text_color)
            status_label.pack(pady=5)
        
        except Exception as e:
            messagebox.showerror("Error", f"Cannot preview file:\n{str(e)}")
    
    def open_output_folder(self):
        """Ouvre le dossier contenant le fichier de sortie"""
        if self.output_path:
            if os.path.isfile(self.output_path):
                folder = os.path.dirname(self.output_path)
            else:
                folder = self.output_path
            
            if os.path.exists(folder):
                if os.name == 'nt':
                    os.startfile(folder)
                elif os.name == 'posix':
                    os.system(f'open "{folder}"' if sys.platform == 'darwin' else f'xdg-open "{folder}"')
                self.update_status(f"Opened folder: {os.path.basename(folder)}")
    
    def clear_all_fields(self):
        """Xóa tất cả các trường nhập liệu"""
        self.search_keyword.set("")
        self.delete_keyword.set("")
        self.url_to_remove.set("")
        self.remove_all_urls_var.set(False)
        self.exact_url_var.set(False)
        self.smart_url_handling.set(True)
        self.update_status("All fields cleared")
    
    def toggle_buttons(self, state):
        """Active/désactive les boutons pendant le traitement"""
        state_str = "normal" if state else "disabled"
        self.find_btn.config(state=state_str)
        self.delete_btn.config(state=state_str)
        self.remove_url_btn.config(state=state_str)
        self.remove_all_btn.config(state=state_str)
        self.remove_duplicates_btn.config(state=state_str)
        self.sort_btn.config(state=state_str)
        self.count_lines_btn.config(state=state_str)
        self.merge_btn.config(state=state_str)
        self.clear_all_btn.config(state=state_str)
        self.preview_btn.config(state=state_str)
    
    def update_status(self, message):
        """Cập nhật trạng thái cho tab 1"""
        self.status_label.config(text=f"Status: {message}")
    
    def update_merge_status(self, message):
        """Cập nhật trạng thái cho tab merge"""
        self.merge_status_label.config(text=f"Status: {message}")


def main():
    root = tk.Tk()
    app = CP10DTU(root)
    root.mainloop()


if __name__ == "__main__":
    main()