import customtkinter as ctk
import src.config as config

class Table(ctk.CTkFrame):
    def __init__(self, master, is_bool, columns, text):
        super().__init__(master)
        self.is_bool = is_bool
        self.columns = columns
        self.table = []

        self.text_label = ctk.CTkLabel(self, text=text)
        self.text_label.pack(anchor="w")

        self.table_frame = ctk.CTkFrame(self, fg_color="#242424")
        self.table_frame.pack(fill="x", anchor="w", expand=True)

        #define the control frame
        self.controls_frame = ctk.CTkFrame(self.table_frame, fg_color="transparent")
        self.controls_frame.pack(side="right", anchor="n", padx=(0, 5))

        self.active = ctk.CTkCheckBox(self.controls_frame, width=20, text="Active")
        self.active.pack()
        self.active.select()

        self.button_add = ctk.CTkButton(self.controls_frame, height=10, width=20, fg_color="green", hover_color="darkgreen", text="Add row", command=self.add_row)
        self.button_add.pack()

        self.button_remove = ctk.CTkButton(self.controls_frame, height=10, width=20, hover_color="crimson", text="Remove row", command=self.remove_row)
        self.button_remove.pack()

        #define the table proper
        self.rows_frame = ctk.CTkFrame(self.table_frame, fg_color="transparent")
        self.rows_frame.pack(padx=(5, 10))

        self.headers = config.WA_TABLE_HEADERS

        if self.columns <= len(self.headers):
            for col in range(columns):
                label = ctk.CTkLabel(self.rows_frame, text=self.headers[col])
                label.grid(row=0, column=col)

            self.add_row()

        self._toggle_button_state()

    def _toggle_button_state(self):
        is_disabled = len(self.table) <= 1

        if is_disabled: 
            state = "disabled"
            color = "gray"
        else:
            state = "normal"
            color =  "red"
        self.button_remove.configure(state=state, fg_color=color)

    def _is_row_empty(self, row):
        tokens = {"", "---"}
        return all(str(value).strip() in tokens for value in row)

    def add_row(self):
        index = len(self.table) + 1
        row = []

        for col in range(self.columns):
            if col == self.columns - 1 and self.is_bool:
                option = ctk.CTkOptionMenu(self.rows_frame, width=105, values=["FOR", "AGAINST"])
                option.set("---")
                option.grid(row=index, column=col)
                row.append(option)
            else:
                entry = ctk.CTkEntry(self.rows_frame, width=105)
                entry.grid(row=index, column=col)
                row.append(entry)

        self.table.append(row)
        self._toggle_button_state()

    def remove_row(self):
        index = len(self.table) - 1

        if index >= 1:
            for col in range(self.columns):
                self.table[index][col].destroy()

            self.table.pop(index)
            self._toggle_button_state()

    def get_data(self):
        data = []
        active = False
        
        if self.active.get() == 1:
            active = True

            for row in self.table:
                widget_data = [widget.get() for widget in row]
                if not self._is_row_empty(widget_data):
                    data.append(widget_data)

        return {"active": active, "table": data}