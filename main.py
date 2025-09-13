import customtkinter as ctk

class ConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("CM ↔ İnç Dönüştürücü")
        self.geometry("400x200")
        ctk.set_appearance_mode("dark")  # "light" da seçebilirsin
        ctk.set_default_color_theme("blue")

        # Başlangıçta cm solda, inç sağda
        self.cm_left = True

        # Değişkenler
        self.left_var = ctk.StringVar()
        self.right_var = ctk.StringVar()

        # Etiketler
        self.left_label = ctk.CTkLabel(self, text="Santimetre (cm)", font=("Arial", 14))
        self.left_label.grid(row=0, column=0, padx=10, pady=10)

        self.right_label = ctk.CTkLabel(self, text="İnç", font=("Arial", 14))
        self.right_label.grid(row=0, column=1, padx=10, pady=10)

        # Giriş kutuları
        self.left_entry = ctk.CTkEntry(self, textvariable=self.left_var, width=150, font=("Arial", 14))
        self.left_entry.grid(row=1, column=0, padx=10, pady=5)
        self.left_entry.bind("<KeyRelease>", self.convert_left)

        self.right_entry = ctk.CTkEntry(self, textvariable=self.right_var, width=150, font=("Arial", 14))
        self.right_entry.grid(row=1, column=1, padx=10, pady=5)
        self.right_entry.bind("<KeyRelease>", self.convert_right)

        # Swap butonu
        self.swap_button = ctk.CTkButton(self, text="↔ Yer Değiştir", command=self.swap_units, font=("Arial", 13))
        self.swap_button.grid(row=2, column=0, columnspan=2, pady=15)

    def convert_left(self, event=None):
        try:
            value = float(self.left_var.get())
            if self.cm_left:
                converted = value / 2.54  # cm → inç
            else:
                converted = value * 2.54  # inç → cm
            self.right_var.set(f"{converted:.2f}")
        except ValueError:
            self.right_var.set("")

    def convert_right(self, event=None):
        try:
            value = float(self.right_var.get())
            if self.cm_left:
                converted = value * 2.54  # inç → cm
            else:
                converted = value / 2.54  # cm → inç
            self.left_var.set(f"{converted:.2f}")
        except ValueError:
            self.left_var.set("")

    def swap_units(self):
        if self.cm_left:
            self.left_label.configure(text="İnç")
            self.right_label.configure(text="Santimetre (cm)")
        else:
            self.left_label.configure(text="Santimetre (cm)")
            self.right_label.configure(text="İnç")

        self.cm_left = not self.cm_left
        self.left_var.set("")
        self.right_var.set("")


if __name__ == "__main__":
    app = ConverterApp()
    app.mainloop()
