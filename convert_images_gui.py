#!/usr/bin/env python3
"""
Aplicație GUI pentru conversie imagini: selectie poze sau folder (cu opțiune subfoldere).
"""
import shutil
import subprocess
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from converter_core import (
    convert_images,
    get_image_files_from_folder,
)

# Formate de ieșire suportate (extensie -> nume afișat)
OUTPUT_FORMATS = [
    ("PNG", "png"),
    ("JPEG", "jpeg"),
    ("WebP", "webp"),
    ("BMP", "bmp"),
    ("TIFF", "tiff"),
]

# Filtru pentru file dialog (selectie poze)
IMAGE_FILE_TYPES = [
    ("Imagini", "*.jpg *.jpeg *.png *.webp *.bmp *.tiff *.tif *.gif *.ico"),
    ("Toate fișierele", "*.*"),
]


def main():
    app = tk.Tk()
    app.title("Converter imagini")
    app.resizable(True, False)
    app.minsize(360, 280)

    # Variabile
    mode = tk.StringVar(value="files")  # "files" | "folder"
    include_subfolders = tk.BooleanVar(value=False)
    selected_paths: list[str] = []
    format_var = tk.StringVar(value="png")

    # --- Frame: Tip selectie
    frame_mode = ttk.LabelFrame(app, text="Tip selectie", padding=8)
    frame_mode.pack(fill=tk.X, padx=10, pady=6)

    ttk.Radiobutton(
        frame_mode,
        text="Selectie poze",
        variable=mode,
        value="files",
    ).pack(anchor=tk.W)
    ttk.Radiobutton(
        frame_mode,
        text="Selectie folder",
        variable=mode,
        value="folder",
    ).pack(anchor=tk.W)

    cb_subfolders = ttk.Checkbutton(
        frame_mode,
        text="Include subfoldere",
        variable=include_subfolders,
    )
    cb_subfolders.pack(anchor=tk.W)

    def update_subfolder_state(*_):
        if mode.get() == "folder":
            cb_subfolders.state(["!disabled"])
        else:
            cb_subfolders.state(["disabled"])
            include_subfolders.set(False)

    mode.trace_add("write", update_subfolder_state)
    update_subfolder_state()

    # --- Buton Deschide + rezumat
    frame_open = ttk.Frame(app, padding=0)
    frame_open.pack(fill=tk.X, padx=10, pady=6)

    lbl_summary = ttk.Label(frame_open, text="Niciun fișier ales.", foreground="gray")
    lbl_summary.pack(anchor=tk.W)

    def on_open():
        nonlocal selected_paths
        if mode.get() == "files":
            paths = filedialog.askopenfilenames(
                title="Alege poze",
                filetypes=IMAGE_FILE_TYPES,
            )
            selected_paths = list(paths)
        else:
            folder = filedialog.askdirectory(title="Alege folder")
            if not folder:
                return
            selected_paths = get_image_files_from_folder(
                folder,
                recursive=include_subfolders.get(),
            )
        if selected_paths:
            lbl_summary.config(
                text=f"{len(selected_paths)} imagine(uri) alese.",
                foreground="",
            )
        else:
            lbl_summary.config(text="Niciun fișier ales.", foreground="gray")

    ttk.Button(frame_open, text="Deschide…", command=on_open).pack(anchor=tk.W, pady=4)

    # --- Format iesire
    frame_format = ttk.LabelFrame(app, text="Format iesire", padding=8)
    frame_format.pack(fill=tk.X, padx=10, pady=6)

    formats_display = [f[0] for f in OUTPUT_FORMATS]
    formats_value = [f[1] for f in OUTPUT_FORMATS]
    combo = ttk.Combobox(
        frame_format,
        textvariable=format_var,
        values=formats_display,
        state="readonly",
        width=12,
    )
    combo.pack(anchor=tk.W)
    combo.current(0)

    # Mapare afișat -> valoare (png, jpeg, ...)
    def get_format_value():
        idx = combo.current()
        return formats_value[idx] if idx >= 0 else "png"

    # --- Converteste
    def on_convert():
        if not selected_paths:
            messagebox.showwarning(
                "Atenție",
                "Alege mai întâi poze sau un folder (butonul „Deschide…”).",
            )
            return
        out_fmt = get_format_value()
        success_count, error_count, err_list = convert_images(
            selected_paths,
            out_format=out_fmt,
            output_dir_behavior="subfolder",
            quality=85,
        )
        if error_count == 0:
            messagebox.showinfo(
                "Gata",
                f"S-au convertit {success_count} imagine(uri) în subfolderul „converted”.",
            )
        else:
            msg = f"Convertite: {success_count}. Erori: {error_count}."
            if err_list:
                msg += "\n\n" + "\n".join(err_list[:10])
                if len(err_list) > 10:
                    msg += f"\n... și încă {len(err_list) - 10} erori."
            messagebox.showwarning("Rezultat", msg)

    ttk.Button(app, text="Converteste", command=on_convert).pack(pady=12)

    # --- Executabil pe Desktop (iconiță)
    frame_desktop = ttk.LabelFrame(app, text="Executabil pe Desktop", padding=8)
    frame_desktop.pack(fill=tk.X, padx=10, pady=6)

    def build_desktop_app():
        try:
            import PyInstaller
        except ImportError:
            messagebox.showinfo(
                "PyInstaller lipsă",
                "Pentru a crea aplicația pe Desktop, instalează mai întâi PyInstaller.\n\n"
                "În Terminal rulează:\npip3 install pyinstaller\n\n"
                "Apoi apasă din nou acest buton.",
            )
            return

        script_dir = Path(__file__).resolve().parent
        desktop = Path.home() / "Desktop"
        app_name = "Converter Imagini"
        app_path = desktop / f"{app_name}.app"

        popup = tk.Toplevel(app)
        popup.title("Se construiește...")
        popup.geometry("340x100")
        popup.transient(app)
        popup.grab_set()
        ttk.Label(popup, text="Se construiește aplicația cu iconiță...\nPoate dura 1–2 minute.").pack(pady=20, padx=20)
        popup.update()

        def do_build():
            err_msg = None
            try:
                # Generează icon.icns dacă nu există (macOS)
                icon_path = script_dir / "icon.icns"
                if sys.platform == "darwin" and not icon_path.exists():
                    subprocess.run(
                        [sys.executable, str(script_dir / "make_icon.py")],
                        cwd=str(script_dir),
                        check=True,
                        capture_output=True,
                    )
                icon_arg = ["--icon", str(icon_path)] if icon_path.exists() else []
                # Build cu PyInstaller
                cmd = [
                    sys.executable, "-m", "PyInstaller",
                    "--windowed",
                    "--name", app_name,
                    "--distpath", str(script_dir / "dist"),
                    "--workpath", str(script_dir / "build"),
                    "--specpath", str(script_dir),
                    *icon_arg,
                    str(script_dir / "convert_images_gui.py"),
                ]
                r = subprocess.run(cmd, cwd=str(script_dir), capture_output=True, text=True, timeout=300)
                if r.returncode != 0:
                    err_msg = r.stderr or r.stdout or "Eroare necunoscută PyInstaller"
                else:
                    built = script_dir / "dist" / f"{app_name}.app"
                    if built.exists():
                        if app_path.exists():
                            shutil.rmtree(app_path)
                        shutil.copytree(built, app_path)
            except subprocess.TimeoutExpired:
                err_msg = "Construirea a depășit timpul limită (5 min)."
            except Exception as e:
                err_msg = str(e)
            popup.after(0, lambda: _finish_build(popup, err_msg, app_path))

        def _finish_build(win, err_msg, path):
            win.grab_release()
            win.destroy()
            if err_msg:
                messagebox.showerror("Eroare la construire", err_msg)
            else:
                messagebox.showinfo(
                    "Gata",
                    f"Aplicația „Converter Imagini” a fost creată pe Desktop.\n\n"
                    f"Poți deschide aplicația cu dublu-click pe iconița de pe Desktop.",
                )

        threading.Thread(target=do_build, daemon=True).start()

    ttk.Button(
        frame_desktop,
        text="Creează aplicație pe Desktop (iconiță)",
        command=build_desktop_app,
    ).pack(anchor=tk.W)

    app.mainloop()


if __name__ == "__main__":
    main()
