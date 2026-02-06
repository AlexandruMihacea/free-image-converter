"""
Logică de listare și conversie imagini. Folosit de GUI sau alte scripturi.
"""
import os
from pathlib import Path

from PIL import Image

# Extensii considerate imagini (Pillow le poate citi)
IMAGE_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff", ".tif",
    ".gif", ".ico", ".ppm", ".pgm", ".pbm", ".pnf",
}


def get_image_files_from_folder(folder_path: str, recursive: bool = False) -> list[str]:
    """
    Returnează lista de căi absolute către fișiere care sunt imagini
    în folder_path. Dacă recursive=True, include și subfolderele.
    """
    folder = Path(folder_path).resolve()
    if not folder.is_dir():
        return []

    paths = []
    if recursive:
        for root, _dirs, files in os.walk(folder):
            for name in files:
                p = Path(root) / name
                if p.suffix.lower() in IMAGE_EXTENSIONS:
                    paths.append(str(p.resolve()))
    else:
        for p in folder.iterdir():
            if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS:
                paths.append(str(p.resolve()))
    return sorted(paths)


def _is_readable_image(path: str) -> bool:
    """Verifică dacă fișierul poate fi deschis ca imagine cu Pillow."""
    try:
        with Image.open(path) as img:
            img.verify()
        return True
    except Exception:
        return False


def convert_image(
    src_path: str,
    out_format: str,
    output_dir: str | None = None,
    quality: int = 85,
) -> tuple[bool, str]:
    """
    Convertește o imagine în formatul out_format (ex: 'png', 'jpeg').
    Dacă output_dir este None, salvează în subfolderul 'converted' al
    directorului unde se află src_path.
    Returnează (success, message).
    """
    src = Path(src_path).resolve()
    if not src.is_file():
        return False, f"Fișier inexistent: {src_path}"

    fmt = out_format.lower().strip()
    if fmt == "jpg":
        fmt = "jpeg"

    if output_dir is None:
        output_dir = src.parent / "converted"
    else:
        output_dir = Path(output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    out_name = src.stem + "." + ("jpg" if fmt == "jpeg" else fmt)
    out_path = output_dir / out_name

    try:
        with Image.open(src) as img:
            rgb = img.convert("RGB") if fmt == "jpeg" and img.mode in ("RGBA", "P") else img
            save_kw = {}
            if fmt == "jpeg":
                save_kw["quality"] = quality
            pil_format = "JPEG" if fmt == "jpeg" else fmt.upper()
            rgb.save(out_path, format=pil_format, **save_kw)
        return True, str(out_path)
    except Exception as e:
        return False, str(e)


def convert_images(
    path_list: list[str],
    out_format: str,
    output_dir_behavior: str = "subfolder",
    quality: int = 85,
) -> tuple[int, int, list[str]]:
    """
    Convertește toate imaginile din path_list în out_format.
    output_dir_behavior: "subfolder" = subfolder converted/ lângă fiecare fișier.
    Returnează (numar_succese, numar_eroari, lista_mesaje_eroare).
    """
    success_count = 0
    error_count = 0
    errors = []

    for src_path in path_list:
        output_dir = None
        if output_dir_behavior == "subfolder":
            output_dir = str(Path(src_path).parent / "converted")

        ok, msg = convert_image(src_path, out_format, output_dir=output_dir, quality=quality)
        if ok:
            success_count += 1
        else:
            error_count += 1
            errors.append(f"{Path(src_path).name}: {msg}")

    return success_count, error_count, errors
