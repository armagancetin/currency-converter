import tkinter as tk
from tkinter import ttk, messagebox
import requests

API_URL = "https://api.frankfurter.app/latest"

def get_supported_currencies():
    """API'den desteklenen para birimlerini çeker."""
    try:
        r = requests.get(f"{API_URL}")
        data = r.json()
        return list(data["rates"].keys()) + [data["base"]]
    except:
        return ["USD", "EUR", "TRY", "GBP", "JPY"]

def convert_currency():
    """Döviz çevirme işlemi."""
    try:
        amount = float(entry_amount.get())
        from_currency = combo_from.get()
        to_currency = combo_to.get()

        if from_currency == to_currency:
            messagebox.showinfo("Bilgi", "Aynı para birimi seçilemez.")
            return

        params = {"amount": amount, "from": from_currency, "to": to_currency}
        r = requests.get(API_URL, params=params)
        r.raise_for_status()
        data = r.json()
        result = data["rates"][to_currency]

        label_result.config(
            text=f"{amount} {from_currency} = {result:.2f} {to_currency}",
            fg="#00b894"
        )
    except ValueError:
        messagebox.showerror("Hata", "Geçerli bir miktar girin.")
    except requests.exceptions.RequestException:
        messagebox.showerror("Hata", "API bağlantı hatası. İnternetinizi kontrol edin.")
    except Exception as e:
        messagebox.showerror("Hata", f"Bir hata oluştu: {e}")


root = tk.Tk()
root.title("💱 Currency Converter")
root.geometry("400x300")
root.resizable(False, False)
root.configure(bg="#f5f6fa")


style = ttk.Style()
style.configure("TButton",
                font=("Segoe UI", 11, "bold"),
                padding=6)
style.map("TButton",
          foreground=[("active", "white")],
          background=[("active", "#00cec9")])
style.configure("TCombobox", font=("Segoe UI", 10))


title = tk.Label(root, text="Real-Time Currency Converter", font=("Segoe UI", 14, "bold"), bg="#f5f6fa", fg="#2d3436")
title.pack(pady=10)


frame_input = tk.Frame(root, bg="#f5f6fa")
frame_input.pack(pady=5)

tk.Label(frame_input, text="Amount:", bg="#f5f6fa", font=("Segoe UI", 11)).grid(row=0, column=0, padx=5)
entry_amount = tk.Entry(frame_input, width=12, font=("Segoe UI", 11))
entry_amount.grid(row=0, column=1, padx=5)


currencies = sorted(get_supported_currencies())

frame_currency = tk.Frame(root, bg="#f5f6fa")
frame_currency.pack(pady=10)

tk.Label(frame_currency, text="From:", bg="#f5f6fa", font=("Segoe UI", 11)).grid(row=0, column=0, padx=5)
combo_from = ttk.Combobox(frame_currency, values=currencies, width=10, state="readonly")
combo_from.set("USD")
combo_from.grid(row=0, column=1, padx=5)

tk.Label(frame_currency, text="→", bg="#f5f6fa", font=("Segoe UI", 12, "bold")).grid(row=0, column=2, padx=5)

tk.Label(frame_currency, text="To:", bg="#f5f6fa", font=("Segoe UI", 11)).grid(row=0, column=3, padx=5)
combo_to = ttk.Combobox(frame_currency, values=currencies, width=10, state="readonly")
combo_to.set("TRY")
combo_to.grid(row=0, column=4, padx=5)


btn_convert = ttk.Button(root, text="Convert", command=convert_currency)
btn_convert.pack(pady=10)


label_result = tk.Label(root, text="", font=("Segoe UI", 12, "bold"), bg="#f5f6fa")
label_result.pack(pady=15)

root.mainloop()
