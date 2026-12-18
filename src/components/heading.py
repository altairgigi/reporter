import customtkinter as ctk

class Heading(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)

        self.grid_columnconfigure((0, 1), weight=0)

        self.month = ctk.CTkEntry(self, placeholder_text="Month")
        self.month.grid(row=0, column=0, sticky="ew", padx=(0, 10))

        self.year = ctk.CTkEntry(self, placeholder_text="Year")
        self.year.grid(row=0, column=1, sticky="ew")

    def get_data(self):
        return {
            "month": self.month.get(),
            "year": self.year.get()
        }