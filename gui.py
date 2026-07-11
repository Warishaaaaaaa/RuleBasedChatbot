import tkinter as tk
from tkinter import messagebox, filedialog
import datetime
from pathlib import Path

import theme
import storage
from chatbot import get_response


# ==========================================================
# Conversation Model
# ==========================================================

class Conversation:

    def __init__(self, title):

        self.title = title

        self.messages = []


# ==========================================================
# GUI
# ==========================================================

class ChatbotGUI:

    def __init__(self):

        self.base_dir = Path(__file__).resolve().parent

        # ---------------- Window ----------------

        self.window = tk.Tk()

        try:
            self.window.iconbitmap(self.base_dir / "assets" / "icon.ico")
        except:
            pass

        self.window.title("Warisha AI Assistant")

        self.window.geometry("980x650")

        self.window.minsize(900, 600)

        self.window.configure(bg=theme.BACKGROUND)

        # ---------------- Keyboard Shortcuts ----------------

        self.window.bind("<Control-n>", lambda e: self.clear_chat())

        self.window.bind("<Control-q>", lambda e: self.window.destroy())

        self.window.bind("<Control-e>", lambda e: self.export_chat())

        self.window.bind("<Control-f>", lambda e: self.search_entry.focus_set())

        # ---------------- Conversations ----------------

        self.conversations = []

        saved = storage.load_chats()

        for chat in saved:

            conversation = Conversation(chat["title"])

            conversation.messages = chat["messages"]

            self.conversations.append(conversation)

        if len(self.conversations) == 0:

            self.current_conversation = Conversation("New Chat")

            self.conversations.append(self.current_conversation)

        else:

            self.current_conversation = self.conversations[0]

        self.filtered_conversations = list(self.conversations)

        # ---------------- Theme ----------------

        self.settings = storage.load_settings()

        if self.settings.get("theme") == "light":

            theme.use_light_theme()

        else:

            theme.use_dark_theme()

        theme.refresh()

        # ---------------- UI ----------------

        self.create_menu()

        self.main_frame = tk.Frame(

            self.window,

            bg=theme.BACKGROUND

        )

        self.main_frame.pack(

            fill="both",

            expand=True

        )

        self.create_sidebar()

        self.create_right_panel()

        self.create_statusbar()

        if len(self.current_conversation.messages) == 0:

            self.add_bot_message(
                "Hello Warisha 👋\nWelcome back!\n\nHow can I help you today?",
                save=True
            )

        else:

            self.load_current_chat()

        self.refresh_history()

        self.window.mainloop()

    # ======================================================
    # Menu
    # ======================================================

    def create_menu(self):

        self.menubar = tk.Menu(

            self.window,

            bg=theme.MENU_BG,

            fg=theme.MENU_TEXT

        )

        # ==================================================
        # FILE
        # ==================================================

        file_menu = tk.Menu(

            self.menubar,

            tearoff=0

        )

        self.file_menu = file_menu

        file_menu.add_command(

            label="New Chat\tCtrl+N",

            command=self.clear_chat

        )

        file_menu.add_command(

            label="Export Chat\tCtrl+E",

            command=self.export_chat

        )

        file_menu.add_separator()

        file_menu.add_command(

            label="Exit\tCtrl+Q",

            command=self.window.destroy

        )

        self.menubar.add_cascade(

            label="File",

            menu=file_menu

        )

        # ==================================================
        # CHAT
        # ==================================================

        chat_menu = tk.Menu(

            self.menubar,

            tearoff=0

        )

        self.chat_menu = chat_menu

        chat_menu.add_command(

            label="Clear Conversation",

            command=self.clear_chat

        )

        self.menubar.add_cascade(

            label="Chat",

            menu=chat_menu

        )

        # ==================================================
        # VIEW
        # ==================================================

        view_menu = tk.Menu(

            self.menubar,

            tearoff=0

        )

        self.view_menu = view_menu

        view_menu.add_command(

            label="Dark Theme",

            command=self.set_dark_theme

        )

        view_menu.add_command(

            label="Light Theme",

            command=self.set_light_theme

        )

        self.menubar.add_cascade(

            label="View",

            menu=view_menu

        )

        # ==================================================
        # SETTINGS
        # ==================================================

        settings_menu = tk.Menu(

            self.menubar,

            tearoff=0

        )

        self.settings_menu = settings_menu

        settings_menu.add_command(

            label="Settings",

            command=self.show_settings

        )

        settings_menu.add_command(

            label="Emoji Picker",

            command=self.open_emoji_picker

        )

        self.menubar.add_cascade(

            label="Settings",

            menu=settings_menu

        )

        # ==================================================
        # HELP
        # ==================================================

        help_menu = tk.Menu(

            self.menubar,

            tearoff=0

        )

        self.help_menu = help_menu

        help_menu.add_command(

            label="User Guide",

            command=self.show_user_guide

        )

        help_menu.add_separator()

        help_menu.add_command(

            label="About",

            command=self.show_about

        )

        self.menubar.add_cascade(

            label="Help",

            menu=help_menu

        )

        self.window.config(

            menu=self.menubar

        )

    # ======================================================
    # Sidebar
    # ======================================================

    def create_sidebar(self):

        self.sidebar = tk.Frame(
            self.main_frame,
            bg=theme.SIDEBAR,
            width=260
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="Chats",
            bg=theme.SIDEBAR,
            fg=theme.TEXT,
            font=("Segoe UI", 16, "bold")
        ).pack(
            anchor="w",
            padx=16,
            pady=(18, 8)
        )

        tk.Button(
            self.sidebar,
            text="+ New Chat",
            bg=theme.BUTTON,
            fg=theme.BUTTON_TEXT,
            activebackground=theme.BUTTON,
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            command=self.clear_chat
        ).pack(
            fill="x",
            padx=16,
            pady=(0, 12)
        )

        self.search_entry = tk.Entry(
            self.sidebar,
            bg=theme.SEARCH_BG,
            fg=theme.SEARCH_TEXT,
            relief="flat",
            insertbackground=theme.TEXT,
            font=("Segoe UI", 10)
        )

        self.search_entry.pack(
            fill="x",
            padx=16,
            pady=(0, 12),
            ipady=6
        )

        self.search_entry.insert(0, "Search chats")

        self.search_entry.bind("<FocusIn>", self.clear_search_placeholder)
        self.search_entry.bind("<FocusOut>", self.restore_search_placeholder)
        self.search_entry.bind("<KeyRelease>", self.search_history)

        history_frame = tk.Frame(
            self.sidebar,
            bg=theme.SIDEBAR
        )

        history_frame.pack(
            fill="both",
            expand=True,
            padx=16,
            pady=(0, 16)
        )

        self.history_list = tk.Listbox(
            history_frame,
            bg=theme.SEARCH_BG,
            fg=theme.SEARCH_TEXT,
            selectbackground=theme.BUTTON,
            selectforeground=theme.BUTTON_TEXT,
            activestyle="none",
            relief="flat",
            highlightthickness=0,
            font=("Segoe UI", 10)
        )

        history_scrollbar = tk.Scrollbar(
            history_frame,
            orient="vertical",
            command=self.history_list.yview
        )

        self.history_list.configure(
            yscrollcommand=history_scrollbar.set
        )

        self.history_scrollbar = history_scrollbar

        self.history_list.pack(
            side="left",
            fill="both",
            expand=True
        )

        history_scrollbar.pack(
            side="right",
            fill="y"
        )

        self.history_list.bind("<<ListboxSelect>>", self.load_selected_chat)

    # Right Panel
    # ======================================================

    def create_right_panel(self):

        self.right_panel = tk.Frame(
            self.main_frame,
            bg=theme.BACKGROUND
        )

        self.right_panel.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.create_header()
        self.create_chat_area()
        self.create_input_area()

    # ======================================================
    # Header
    # ======================================================

    def create_header(self):

        self.header = tk.Frame(
            self.right_panel,
            bg=theme.HEADER,
            height=70
        )

        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        self.header_title = tk.Label(
            self.header,
            text="Warisha AI Assistant",
            bg=theme.HEADER,
            fg=theme.TEXT,
            font=("Segoe UI", 17, "bold")
        )

        self.header_title.pack(
            pady=(10, 0)
        )

        self.header_subtitle = tk.Label(
            self.header,
            text="Professional Rule-Based Desktop Chatbot",
            bg=theme.HEADER,
            fg=theme.SECONDARY_TEXT,
            font=("Segoe UI", 9)
        )

        self.header_subtitle.pack()

    # ======================================================
    # Chat Area
    # ======================================================

    def create_chat_area(self):

        self.chat_container = tk.Frame(
            self.right_panel,
            bg=theme.BACKGROUND
        )

        self.chat_container.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        self.canvas = tk.Canvas(
            self.chat_container,
            bg=theme.BACKGROUND,
            highlightthickness=0
        )

        self.scrollbar = tk.Scrollbar(
            self.chat_container,
            orient="vertical",
            command=self.canvas.yview
        )

        self.canvas.configure(
            yscrollcommand=self.scrollbar.set
        )

        self.scrollbar.pack(
            side="right",
            fill="y"
        )

        self.canvas.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.messages_frame = tk.Frame(
            self.canvas,
            bg=theme.BACKGROUND
        )

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.messages_frame,
            anchor="nw"
        )

        self.messages_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfig(
                self.canvas_window,
                width=e.width
            )
        )

    # ======================================================
    # Input Area
    # ======================================================

    def create_input_area(self):

        self.bottom = tk.Frame(
            self.right_panel,
            bg=theme.HEADER,
            height=72
        )

        self.bottom.pack(fill="x")
        self.bottom.pack_propagate(False)

        self.entry = tk.Entry(
            self.bottom,
            bg=theme.ENTRY_BG,
            fg=theme.ENTRY_TEXT,
            relief="flat",
            insertbackground=theme.TEXT,
            font=("Segoe UI", 11)
        )

        self.entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(15, 10),
            pady=15
        )

        self.entry.focus()

        self.entry.bind(
            "<Return>",
            self.send_message
        )

        self.send_button = tk.Button(
            self.bottom,
            text="➤ Send",
            bg=theme.BUTTON,
            fg=theme.BUTTON_TEXT,
            activebackground=theme.BUTTON,
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            command=self.button_clicked
        )

        self.send_button.pack(
            side="right",
            padx=(0, 15),
            pady=15
        )

    # ======================================================
    # Status Bar
    # ======================================================

    def create_statusbar(self):

        self.status = tk.Label(
            self.window,
            text="Ready",
            anchor="w",
            padx=10,
            bg=theme.STATUS_BG,
            fg=theme.STATUS_TEXT,
            font=("Segoe UI", 9)
        )

        self.status.pack(
            side="bottom",
            fill="x"
        )   
        # ======================================================
    # Bot Bubble
    # ======================================================

    def add_bot_message(self, text, save=True):

        outer = tk.Frame(
            self.messages_frame,
            bg=theme.BACKGROUND
        )

        outer.pack(
            anchor="w",
            fill="x",
            padx=12,
            pady=8
        )

        bubble = tk.Label(
            outer,
            text=text,
            bg=theme.BOT_BUBBLE,
            fg=theme.TEXT,
            justify="left",
            wraplength=520,
            padx=14,
            pady=10,
            font=("Segoe UI", 11)
        )

        bubble.pack(
            anchor="w"
        )

        timestamp = datetime.datetime.now().strftime("%I:%M %p")

        tk.Label(
            outer,
            text=timestamp,
            bg=theme.BACKGROUND,
            fg=theme.SECONDARY_TEXT,
            font=("Segoe UI", 8)
        ).pack(
            anchor="w"
        )

        if save:

            self.current_conversation.messages.append(
                ("bot", text)
            )

            storage.save_chats(
                self.conversations
            )

        self.canvas.update_idletasks()

        self.canvas.yview_moveto(1.0)

    # ======================================================
    # User Bubble
    # ======================================================

    def add_user_message(self, text, save=True):

        outer = tk.Frame(
            self.messages_frame,
            bg=theme.BACKGROUND
        )

        outer.pack(
            anchor="e",
            fill="x",
            padx=12,
            pady=8
        )

        bubble = tk.Label(
            outer,
            text=text,
            bg=theme.USER_BUBBLE,
            fg="white",
            justify="left",
            wraplength=520,
            padx=14,
            pady=10,
            font=("Segoe UI", 11)
        )

        bubble.pack(
            anchor="e"
        )

        timestamp = datetime.datetime.now().strftime("%I:%M %p")

        tk.Label(
            outer,
            text=timestamp,
            bg=theme.BACKGROUND,
            fg=theme.SECONDARY_TEXT,
            font=("Segoe UI", 8)
        ).pack(
            anchor="e"
        )

        if save:

            self.current_conversation.messages.append(
                ("user", text)
            )

            # Rename chat using first user message
            if (
                self.current_conversation.title.startswith("Chat")
                or self.current_conversation.title == "New Chat"
            ):

                title = text.strip()

                if len(title) > 28:
                    title = title[:28] + "..."

                self.current_conversation.title = title

                self.update_history_list(
                    self.conversations
                )

            storage.save_chats(
                self.conversations
            )

        self.canvas.update_idletasks()

        self.canvas.yview_moveto(1.0)

    # ======================================================
    # Send Button
    # ======================================================

    def button_clicked(self):

        self.send_message()

    # ======================================================
    # Send Message
    # ======================================================

    def send_message(self, event=None):

        message = self.entry.get().strip()

        if not message:

            return

        self.add_user_message(message)

        self.entry.delete(0, tk.END)

        self.status.config(
            text="🤖 Typing..."
        )

        self.window.update()

        self.window.after(
            450,
            lambda msg=message: self._process_response(msg)
        )

    # ======================================================
    # Process bot response
    # ======================================================

    def _process_response(self, message):

        response = get_response(message)

        self.add_bot_message(response)

        self.status.config(
            text="Ready"
        )

    # ======================================================
    # Load Selected Chat
    # ======================================================

    def load_selected_chat(self, event=None):

        selected = self.history_list.curselection()

        if not selected:

            return

        index = selected[0]

        self.current_conversation = self.filtered_conversations[index]

        for widget in self.messages_frame.winfo_children():

            widget.destroy()

        for sender, message in self.current_conversation.messages:

            if sender == "user":

                self.add_user_message(
                    message,
                    save=False
                )

            else:

                self.add_bot_message(
                    message,
                    save=False
                )
        # ======================================================
    # Clear Chat
    # ======================================================

    def clear_chat(self):

        self.current_conversation = Conversation(
            "New Chat"
        )

        self.conversations.append(
            self.current_conversation
        )

        self.filtered_conversations = self.conversations

        self.update_history_list(
            self.filtered_conversations
        )

        storage.save_chats(
            self.conversations
        )

        for widget in self.messages_frame.winfo_children():

            widget.destroy()

        self.add_bot_message(
            "Hello Warisha 👋\nWelcome back!\n\nHow can I help you today?"
        )

        self.status.config(
            text="New conversation created."
        )

        self.refresh_history()

    # ======================================================
    # Theme Helpers
    # ======================================================

    def apply_theme(self):

        theme.refresh()

        self.window.configure(bg=theme.BACKGROUND)

        self.main_frame.configure(bg=theme.BACKGROUND)

        self.sidebar.configure(bg=theme.SIDEBAR)

        self.header.configure(bg=theme.HEADER)

        self.header_title.configure(bg=theme.HEADER, fg=theme.TEXT)

        self.header_subtitle.configure(
            bg=theme.HEADER,
            fg=theme.SECONDARY_TEXT
        )

        self.chat_container.configure(bg=theme.BACKGROUND)

        self.canvas.configure(bg=theme.BACKGROUND)

        self.messages_frame.configure(bg=theme.BACKGROUND)

        self.bottom.configure(bg=theme.HEADER)

        self.entry.configure(
            bg=theme.ENTRY_BG,
            fg=theme.ENTRY_TEXT,
            insertbackground=theme.TEXT
        )

        self.send_button.configure(
            bg=theme.BUTTON,
            fg=theme.BUTTON_TEXT,
            activebackground=theme.BUTTON
        )

        self.status.configure(
            bg=theme.STATUS_BG,
            fg=theme.STATUS_TEXT
        )

        self.history_list.configure(
            bg=theme.SEARCH_BG,
            fg=theme.SEARCH_TEXT,
            selectbackground=theme.BUTTON,
            selectforeground=theme.BUTTON_TEXT
        )

        self.search_entry.configure(
            bg=theme.SEARCH_BG,
            fg=theme.SEARCH_TEXT,
            insertbackground=theme.TEXT
        )

        self.sidebar.configure(bg=theme.SIDEBAR)

        for widget in self.sidebar.winfo_children():
            if isinstance(widget, tk.Label):
                widget.configure(bg=theme.SIDEBAR, fg=theme.TEXT)
            elif isinstance(widget, tk.Button):
                widget.configure(
                    bg=theme.BUTTON,
                    fg=theme.BUTTON_TEXT,
                    activebackground=theme.BUTTON
                )
            elif isinstance(widget, tk.Entry):
                widget.configure(
                    bg=theme.SEARCH_BG,
                    fg=theme.SEARCH_TEXT,
                    insertbackground=theme.TEXT
                )

        self.menubar.configure(bg=theme.MENU_BG, fg=theme.MENU_TEXT)
        self.file_menu.configure(bg=theme.MENU_BG, fg=theme.MENU_TEXT)
        self.chat_menu.configure(bg=theme.MENU_BG, fg=theme.MENU_TEXT)
        self.view_menu.configure(bg=theme.MENU_BG, fg=theme.MENU_TEXT)
        self.settings_menu.configure(bg=theme.MENU_BG, fg=theme.MENU_TEXT)
        self.help_menu.configure(bg=theme.MENU_BG, fg=theme.MENU_TEXT)

        self.load_current_chat()

    # ======================================================
    # Search History
    # ======================================================

    def search_history(self, event=None):

        keyword = self.search_entry.get().strip().lower()

        if keyword == "search chats":

            keyword = ""

        if keyword == "":

            self.filtered_conversations = self.conversations

        else:

            self.filtered_conversations = [

                conversation

                for conversation in self.conversations

                if keyword in conversation.title.lower()

            ]

        self.update_history_list(
            self.filtered_conversations
        )

    def clear_search_placeholder(self, event=None):

        if self.search_entry.get() == "Search chats":

            self.search_entry.delete(0, tk.END)

    def restore_search_placeholder(self, event=None):

        if self.search_entry.get().strip() == "":

            self.search_entry.insert(0, "Search chats")

            self.filtered_conversations = self.conversations

            self.update_history_list(self.filtered_conversations)

    def refresh_history(self):

        self.filtered_conversations = list(self.conversations)

        self.update_history_list(self.filtered_conversations)

        try:

            index = self.filtered_conversations.index(self.current_conversation)

            self.history_list.selection_clear(0, tk.END)

            self.history_list.selection_set(index)

            self.history_list.see(index)

        except ValueError:

            pass

    # ======================================================
    # Update History
    # ======================================================

    def update_history_list(self, conversations):

        self.history_list.delete(0, tk.END)

        for conversation in conversations:

            self.history_list.insert(
                tk.END,
                conversation.title
            )

    # ======================================================
    # Load Current Chat
    # ======================================================

    def load_current_chat(self):

        for widget in self.messages_frame.winfo_children():

            widget.destroy()

        for sender, message in self.current_conversation.messages:

            if sender == "user":

                self.add_user_message(
                    message,
                    save=False
                )

            else:

                self.add_bot_message(
                    message,
                    save=False
                )

    # ======================================================
    # Export Chat
    # ======================================================

    def export_chat(self):

        if len(self.current_conversation.messages) == 0:

            messagebox.showinfo(
                "Export",
                "Nothing to export."
            )

            return

        filename = filedialog.asksaveasfilename(

            defaultextension=".txt",

            filetypes=[

                ("Text File", "*.txt")

            ],

            initialfile=self.current_conversation.title

        )

        if filename == "":

            return

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write("Warisha AI Assistant\n")
            file.write("=" * 45 + "\n\n")

            for sender, message in self.current_conversation.messages:

                if sender == "user":

                    file.write("You : ")

                else:

                    file.write("Warisha AI : ")

                file.write(message + "\n\n")

        messagebox.showinfo(
            "Export",
            "Conversation exported successfully."
        )

    # ======================================================
    # Theme
    # ======================================================

    def set_dark_theme(self):

        self.settings["theme"] = "dark"

        storage.save_settings(self.settings)

        theme.use_dark_theme()

        theme.refresh()

        self.apply_theme()

        messagebox.showinfo(
            "Theme",
            "Dark Theme applied successfully."
        )

    def set_light_theme(self):

        self.settings["theme"] = "light"

        storage.save_settings(self.settings)

        theme.use_light_theme()

        theme.refresh()

        self.apply_theme()

        messagebox.showinfo(
            "Theme",
            "Light Theme applied successfully."
        )

    # ======================================================
    # Settings
    # ======================================================

    def show_settings(self):

        messagebox.showinfo(

            "Settings",

            "Settings panel will contain\n\n"
            "• Theme\n"
            "• Font Size\n"
            "• Bot Name\n"
            "• Future Preferences"

        )

    # ======================================================
    # About
    # ======================================================

    def show_about(self):

        messagebox.showinfo(

            "About Warisha AI",

            "Warisha AI Assistant\n\n"
            "Version 1.1\n\n"
            "A Professional Rule-Based Desktop Chatbot\n"
            "built using Python and Tkinter.\n\n"
            "Developer\n"
            "Warisha Amjad\n"
            "BS Software Engineering\n"
            "Government College University Faisalabad"

        )

    # ======================================================
    # User Guide
    # ======================================================

    def show_user_guide(self):

        messagebox.showinfo(

            "User Guide",

            "Welcome to Warisha AI Assistant.\n\n"

            "This is a Rule-Based Chatbot.\n\n"

            "Features\n"

            "• New Chat\n"

            "• Search History\n"

            "• Export Conversation\n"

            "• Emoji Picker\n"

            "• Dark & Light Theme\n\n"

            "Keyboard Shortcuts\n\n"

            "Ctrl + N  → New Chat\n"

            "Ctrl + F  → Search\n"

            "Ctrl + E  → Export\n"

            "Ctrl + Q  → Exit"

        )

    # ======================================================
    # Emoji Picker
    # ======================================================

    def open_emoji_picker(self):

        picker = tk.Toplevel(self.window)

        picker.title("Emoji Picker")

        picker.geometry("320x160")

        picker.resizable(False, False)

        emojis = [

            "😀","😂","😊","😍",

            "😎","👍","❤️","🎉",

            "🤖","🔥","💻","🚀"

        ]

        frame = tk.Frame(picker)

        frame.pack(expand=True)

        for emoji in emojis:

            tk.Button(

                frame,

                text=emoji,

                width=4,

                command=lambda e=emoji:self.insert_emoji(e)

            ).pack(

                side="left",

                padx=3,

                pady=15

            )

    def insert_emoji(self, emoji):

        self.entry.insert(
            tk.END,
            emoji
        )


# ==========================================================
# Start Application
# ==========================================================

if __name__ == "__main__":

    ChatbotGUI()           
