import logging
from tkinter import filedialog, messagebox, TclError
import customtkinter as ctk
from src.components.heading import Heading
from src.components.textarea import TextArea
from src.components.table import Table
from src.components.popfieldgroup import PopFieldGroup
from src.components.pollfieldgroup import PollFieldGroup
from src.formatter import format
import src.config as config

logger = logging.getLogger(__name__)

class Frame(ctk.CTkScrollableFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        #define the master frame grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0, minsize=120)
        self.grid_rowconfigure(1, weight=1, minsize=200)
        self.grid_rowconfigure(2, weight=1, minsize=100)
        self.grid_rowconfigure(3, weight=0, minsize=120)

        #place the section frames
        self.top_frame = ctk.CTkFrame(self)
        self.top_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

        self.text_areas_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.text_areas_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        self.tables_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.tables_frame.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)

        self.poll_results = PollFieldGroup(self, "Poll Results")
        self.poll_results.grid(row=3, column=0, sticky="ew", padx=10, pady=10)

        #configure the first section frame
        self.top_frame.grid_rowconfigure(0, weight=1)
        self.top_frame.grid_columnconfigure(0, weight=1)
        self.top_frame.grid_columnconfigure(1, weight=0)

        #populates the first section frame
        self.top_frame_data = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        self.top_frame_data.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        self.top_frame_data.grid_columnconfigure(0, weight=1)

        self.heading = Heading(self.top_frame_data)
        self.heading.grid(row=0, column=0, sticky="ew", pady=(0, 8))

        self.population_section = PopFieldGroup(self.top_frame_data, "Population Data")
        self.population_section.grid(row=1, column=0, sticky="ew")

        self.top_frame_buttons = ctk.CTkFrame(self.top_frame, fg_color="transparent")
        self.top_frame_buttons.grid(row=0, column=1, sticky="ne")
        self.top_frame_buttons.grid_columnconfigure((0, 1), weight=0)

        self.button_save = ctk.CTkButton(
            self.top_frame_buttons, 
            fg_color="green", 
            hover_color="darkgreen", 
            text="Save to file", 
            command=self.handle_save
        )
        self.button_save.grid(column=0, row=0, padx=(0, 10), pady=5)

        self.button_copy = ctk.CTkButton(
            self.top_frame_buttons, 
            fg_color="yellow", 
            hover_color="gold", 
            text_color="black", 
            text="Copy to clipboard", 
            command=self.handle_copy
        )
        self.button_copy.grid(column=1, row=0, pady=5)

        #configure the second section frame
        self.text_areas_frame.grid_rowconfigure((0, 1), weight=1)
        self.text_areas_frame.grid_columnconfigure((0, 1), weight=1)

        #populate the second section frame
        self.officers_updates = TextArea(self.text_areas_frame, "Regional Officers Updates")
        self.officers_updates.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

        self.moderation_updates = TextArea(self.text_areas_frame, "Moderation Updates")
        self.moderation_updates.grid(row=0, column=1, sticky="nsew")

        self.cabinet_updates = TextArea(self.text_areas_frame, "Cabinet Updates")
        self.cabinet_updates.grid(row=1, column=0, sticky="nsew", padx=(0, 10))

        self.commission_updates = TextArea(self.text_areas_frame, "Commission Updates")
        self.commission_updates.grid(row=1, column=1, sticky="nsew")

        #configure the third section frame
        self.tables_frame.grid_rowconfigure(0, weight=1)
        self.tables_frame.grid_columnconfigure((0, 1, 2), weight=1)

        #populate the third section frame
        self.ga_table = Table(self.tables_frame, True, config.A_TABLE_COLUMNS, "General Assembly")
        self.ga_table.grid(row=0, column=0, sticky="new")

        self.sc_table = Table(self.tables_frame, True, config.A_TABLE_COLUMNS, "Security Council")
        self.sc_table.grid(row=0, column=1, sticky="new", padx=10)

        self.authorship_table = Table(self.tables_frame, False, config.B_TABLE_COLUMNS, "Autorships")
        self.authorship_table.grid(row=0, column=2, sticky="new")

    def _collect_data(self):
        sources = {
            "heading": self.heading.get_data,
            "population": self.population_section.get_data,
            "officers": self.officers_updates.get_data,
            "moderation": self.moderation_updates.get_data,
            "cabinet": self.cabinet_updates.get_data,
            "commission": self.commission_updates.get_data,
            "ga": self.ga_table.get_data,
            "sc": self.sc_table.get_data,
            "authorships": self.authorship_table.get_data,
            "poll": self.poll_results.get_data
        }

        data = {}

        for section, getter in sources.items():
            try:
                data[section] = getter()
            except Exception as e:
                logger.exception("Error during reading of section '%s", section)
                raise RuntimeError(f"Impossible to read data from section '{section}") from e

        return data

    def _generate_report(self):
        try:
            data = self._collect_data()
            return format(data)
        except RuntimeError:
            raise
        except Exception as e:
            logger.exception("Error during formatting of BBCode")
            raise RuntimeError("Impossible to generate BBCode") from e
    
    def handle_save(self):
        try:
            bbcode = self._generate_report()
        except RuntimeError as e:
            messagebox.showerror("Generation Error", str(e))
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files","*.*")],
            title="Save BBCode Report"
        )

        if not filepath:
            return

        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(bbcode)
        except Exception as e:
            logger.exception("Error while saving on '%s'", filepath)
            messagebox.showerror(
                "Save Error",
                f"Impossible to save file.\nException: {e}",
            )
            return

        messagebox.showinfo(
            "Save succesfull",
            f"Report saved in:\n{filepath}"
        )

    def handle_copy(self):
        try:
            bbcode = self._generate_report()
        except RuntimeError as e:
            messagebox.showerror("Generation Error", str(e))
            return
        try:
            self.clipboard_clear()
            self.clipboard_append(bbcode)
            self.update_idletasks()
        except TclError as e:
            logger.exception("Error while accessing the clipboard")
            messagebox.showerror(
                "Clipboard Error",
                f"Impossible to copy report to clipboard: {e}"
            )