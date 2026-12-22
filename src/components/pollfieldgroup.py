import customtkinter as ctk

class PollFieldGroup(ctk.CTkFrame):
    def __init__(self, master, text):
        super().__init__(master)

        #configure container
        self.grid_columnconfigure(0, weight=0)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)

        #populate container
        self.label = ctk.CTkLabel(self, text=text)
        self.label.grid(row=0, column=0, sticky="w")

        self.votes_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.votes_frame.grid(row=1, column=0, sticky="w", pady=(0, 5))

        self.valid_votes = ctk.CTkEntry(self.votes_frame, placeholder_text="Valid votes")
        self.valid_votes.grid(row=0, column=0, sticky="ew", padx=(0, 5))

        self.total_votes = ctk.CTkEntry(self.votes_frame, placeholder_text="Total votes")
        self.total_votes.grid(row=0, column=1, sticky="ew")

        self.entry_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.entry_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.entry_frame.grid(row=2, column=0, sticky="w")

        #populate entry frame
        self.entry1A = ctk.CTkEntry(self.entry_frame, placeholder_text="Officer 1")
        self.entry1A.grid(row=0, column=0, pady=(0, 5), padx=(0, 5))
        self.entry1B = ctk.CTkEntry(self.entry_frame, placeholder_text="Vote (es. 8.0)")
        self.entry1B.grid(row=0, column=1, pady=(0, 5), padx=(0, 10))
        self.entry2A = ctk.CTkEntry(self.entry_frame, placeholder_text="Officer 2")
        self.entry2A.grid(row=0, column=2, pady=(0, 5), padx=(0, 5))
        self.entry2B = ctk.CTkEntry(self.entry_frame, placeholder_text="Vote (es. 8.0)")
        self.entry2B.grid(row=0, column=3, pady=(0, 5), padx=(0, 10))
        self.entry3A = ctk.CTkEntry(self.entry_frame, placeholder_text="Officer 3")
        self.entry3A.grid(row=0, column=4, pady=(0, 5), padx=(0, 5))
        self.entry3B = ctk.CTkEntry(self.entry_frame, placeholder_text="Vote (es. 8.0)")
        self.entry3B.grid(row=0, column=5, pady=(0, 5))
        self.entry4A = ctk.CTkEntry(self.entry_frame, placeholder_text="Officer 4")
        self.entry4A.grid(row=1, column=0, pady=(0, 5), padx=(0, 5))
        self.entry4B = ctk.CTkEntry(self.entry_frame, placeholder_text="Vote (es. 8.0)")
        self.entry4B.grid(row=1, column=1, pady=(0, 5), padx=(0, 10))
        self.entry5A = ctk.CTkEntry(self.entry_frame, placeholder_text="Officer 5")
        self.entry5A.grid(row=1, column=2, pady=(0, 5), padx=(0, 5))
        self.entry5B = ctk.CTkEntry(self.entry_frame, placeholder_text="Vote (es. 8.0)")
        self.entry5B.grid(row=1, column=3, pady=(0, 5), padx=(0, 10))
        self.entry6A = ctk.CTkEntry(self.entry_frame, placeholder_text="Officer 6")
        self.entry6A.grid(row=1, column=4, pady=(0, 5), padx=(0, 5))
        self.entry6B = ctk.CTkEntry(self.entry_frame, placeholder_text="Vote (es. 8.0)")
        self.entry6B.grid(row=1, column=5, pady=(0, 5))

        #define entries dictionary
        self.officer_entries = [
            [self.entry1A, self.entry1B],
            [self.entry2A, self.entry2B],
            [self.entry3A, self.entry3B],
            [self.entry4A, self.entry4B],
            [self.entry5A, self.entry5B],
            [self.entry6A, self.entry6B]
        ]

        #set image frame
        self.image_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.image_frame.grid_rowconfigure(0, weight=1)
        self.image_frame.grid_columnconfigure(0, weight=1)
        self.image_frame.grid(row=3, column= 0, sticky="ew")

        self.image_url = ctk.CTkEntry(self.image_frame, placeholder_text="Image url")
        self.image_url.grid(sticky="ew")

    def get_data(self):
        vote_data = {
            "valid_votes": self.valid_votes.get(),
            "total_votes": self.total_votes.get()
        }

        officers_data = []

        for entry_a, entry_b in self.officer_entries:
            officer = entry_a.get()
            vote = entry_b.get()

            if not officer.strip() and not vote.strip():
                continue
            officers_data.append({"officer": officer, "vote": vote})
    

        image_url = self.image_url.get()

        return {
            "votes": vote_data,
            "officers": officers_data,
            "image_url": image_url
        }