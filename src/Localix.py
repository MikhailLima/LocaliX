# ============================
# LocaliX – YML Translator
# © 2026 Mikhail Monteiro de Lima
# ============================

import os
import sys
import json
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime

# ----------------------------
# Constantes e paths
# ----------------------------
APP_NAME = "LocaliX"
VERSION = "1.0.0"

APPDATA_DIR = os.path.join(os.getenv("APPDATA"), "LocaliX")
CONFIG_PATH = os.path.join(APPDATA_DIR, "config.json")
LOG_PATH = os.path.join(APPDATA_DIR, "localix.log")

SUPPORTED_EXT = ".yml"

# ----------------------------
# Utilidades básicas
# ----------------------------
def ensure_appdata():
    os.makedirs(APPDATA_DIR, exist_ok=True)

def log(msg):
    ensure_appdata()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {msg}"
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    details_text.configure(state="normal")
    details_text.insert("end", line + "\n")
    details_text.see("end")
    details_text.configure(state="disabled")

def load_config():
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "theme": "default",
        "scale": 100
    }

def save_config(cfg):
    ensure_appdata()
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(cfg, f, indent=2)

# ----------------------------
# Tradução (mock / placeholder)
# ----------------------------
def translate_files(folder):
    yml_files = []
    for root, _, files in os.walk(folder):
        for f in files:
            if f.lower().endswith(SUPPORTED_EXT):
                yml_files.append(os.path.join(root, f))

    if not yml_files:
        raise FileNotFoundError

    backup_dir = os.path.join(folder, "_LocaliX_backup")
    os.makedirs(backup_dir, exist_ok=True)

    log(f"Backup criado em: {backup_dir}")

    for path in yml_files:
        base = os.path.basename(path)
        backup_path = os.path.join(backup_dir, base)
        if not os.path.exists(backup_path):
            with open(path, "rb") as src, open(backup_path, "wb") as dst:
                dst.write(src.read())

        # Aqui entraria a tradução real (API / internet)
        log(f"Arquivo traduzido: {path}")

    log("Tradução finalizada com sucesso.")

# ----------------------------
# GUI principal
# ----------------------------
root = tk.Tk()
root.title("LocaliX – YML Translator")
root.geometry("900x600")

style = ttk.Style(root)
style.theme_use("default")

config = load_config()
root.tk.call("tk", "scaling", config["scale"] / 100)

# ----------------------------
# Notebook (abas)
# ----------------------------
notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=10)

# ============================
# ABA PRINCIPAL
# ============================
tab_main = ttk.Frame(notebook)
notebook.add(tab_main, text="Principal")

selected_folder = tk.StringVar(value="Nenhuma pasta selecionada")

def select_folder():
    path = filedialog.askdirectory()
    if path:
        selected_folder.set(path)
        log(f"Pasta selecionada: {path}")

def start_translation():
    folder = selected_folder.get()
    if not folder or not os.path.isdir(folder):
        messagebox.showwarning(
            "Pasta não selecionada ⚠️",
            "Você precisa selecionar uma pasta antes de iniciar a tradução."
        )
        return

    messagebox.showinfo(
        "Aviso importante",
        "A tradução utiliza conexão com a internet.\n\n"
        "Arquivos originais serão substituídos, mas um backup será criado automaticamente."
    )

    def run():
        try:
            log("Iniciando tradução...")
            translate_files(folder)
            messagebox.showinfo(
                "Tradução concluída com sucesso ✅",
                "Tradução concluída com sucesso!\n\n"
                "Para mais informações, consulte a aba Detalhes."
            )
        except FileNotFoundError:
            messagebox.showerror(
                "Nenhum arquivo compatível ❌",
                "Nenhum arquivo de idioma (.yml) foi encontrado na pasta selecionada.\n\n"
                "Para saber mais sobre compatibilidade, acesse Ajuda & Compatibilidade."
            )
        except Exception as e:
            log(f"Erro: {e}")
            messagebox.showerror("Erro inesperado ❌", str(e))

    threading.Thread(target=run, daemon=True).start()

ttk.Button(tab_main, text="Selecionar pasta", command=select_folder).pack(pady=10)
ttk.Label(tab_main, textvariable=selected_folder, wraplength=700).pack(pady=5)
ttk.Button(tab_main, text="Iniciar tradução", command=start_translation).pack(pady=20)

# ============================
# ABA DETALHES
# ============================
tab_details = ttk.Frame(notebook)
notebook.add(tab_details, text="Detalhes")

details_text = tk.Text(tab_details, state="disabled", wrap="word")
details_text.pack(fill="both", expand=True, padx=5, pady=5)

def open_log():
    if os.path.exists(LOG_PATH):
        os.startfile(LOG_PATH)
    else:
        messagebox.showinfo("Log", "Nenhum log disponível ainda.")

ttk.Button(tab_details, text="Abrir arquivo de log", command=open_log).pack(pady=5)

# ============================
# ABA PERSONALIZAÇÃO
# ============================
tab_settings = ttk.Frame(notebook)
notebook.add(tab_settings, text="Personalização")

def change_scale(val):
    root.tk.call("tk", "scaling", float(val) / 100)
    config["scale"] = int(float(val))
    save_config(config)

ttk.Label(tab_settings, text="Escala da interface (%)").pack(pady=10)
scale = ttk.Scale(tab_settings, from_=50, to=200, orient="horizontal", command=change_scale)
scale.set(config["scale"])
scale.pack(pady=5)

ttk.Label(
    tab_settings,
    text="Temas (estrutura pronta para expansão futura)"
).pack(pady=20)

# ============================
# ABA AJUDA & COMPATIBILIDADE
# ============================
tab_help = ttk.Frame(notebook)
notebook.add(tab_help, text="Ajuda & Compatibilidade")

help_text = tk.Text(tab_help, wrap="word", state="normal")
help_text.pack(fill="both", expand=True, padx=10, pady=10)

help_text.insert("end",
    "O LocaliX foi criado para atender uma demanda comum de jogadores:\n"
    "traduzir automaticamente arquivos de idioma (.yml) usados em jogos da Paradox.\n\n"
    "A tradução requer conexão com a internet e é automática, podendo ocasionalmente "
    "apresentar pequenas incoerências por não haver revisão humana.\n\n"
    "Jogos compatíveis incluem, mas não se limitam a:\n"
    "- Europa Universalis IV\n"
    "- Crusader Kings II / III\n"
    "- Victoria 2 / 3\n"
    "- Hearts of Iron IV\n"
    "- Stellaris\n\n"
    "Além destes, jogos futuros que utilizem arquivos .yml como idioma também são compatíveis."
)

help_text.configure(state="disabled")

# ============================
# ABA SOBRE
# ============================
tab_about = ttk.Frame(notebook)
notebook.add(tab_about, text="Sobre")

ttk.Label(tab_about, text="LocaliX", font=("Segoe UI", 16, "bold")).pack(pady=10)
ttk.Label(tab_about, text=f"Versão {VERSION}").pack(pady=5)

ttk.Label(
    tab_about,
    text="© 2026 Mikhail Monteiro de Lima\nTodos os direitos reservados."
).pack(pady=15)

ttk.Label(
    tab_about,
    text="Email: mikhailmonteirodelima@gmail.com"
).pack(pady=5)

# ----------------------------
# Rodapé (somente versão)
# ----------------------------
footer = ttk.Label(root, text=f"Versão: {VERSION}", anchor="e")
footer.pack(fill="x", side="bottom", padx=10, pady=5)

# ----------------------------
# Inicialização
# ----------------------------
log("LocaliX iniciado.")
root.mainloop()
