# Converter imagini

Aplicație open source cu interfață grafică pentru conversia imaginilor: poți alege fișiere sau un folder (cu opțiune de subfoldere) și formatul de ieșire (PNG, JPEG, WebP, BMP, TIFF).

## Ce poate face

- **Selectie fișiere** – alegi manual imaginile de convertit
- **Selectie folder** – convertești toate imaginile dintr-un folder, cu opțiune **Include subfoldere**
- **Formate suportate** – PNG, JPEG, WebP, BMP, TIFF
- **Salvare** – fișierele convertite se pun în subfolderul `converted/` lângă fiecare imagine originală

## Cerințe

- Python 3.10+
- [Pillow](https://pypi.org/project/Pillow/) (instalare prin `requirements.txt`)

## Instalare

1. Clonează sau descarcă proiectul și intră în folderul lui:

```bash
git clone https://github.com/<user>/free-image-converter.git
cd free-image-converter
```

2. Instalează dependențele:

```bash
pip3 install -r requirements.txt
```

## Rulare

```bash
python3 convert_images_gui.py
```

Se deschide fereastra aplicației; de acolo alegi fișierele sau folderul, formatul de ieșire și apeși **Converteste**.

## Executabil (opțional)

Dacă vrei o aplicație pe care o poți deschide cu dublu-click (fără Terminal):

- **Din aplicație:** rulează `python3 convert_images_gui.py`, apoi în secțiunea **„Executabil pe Desktop”** apasă **„Creează aplicație pe Desktop (iconiță)”**. Trebuie instalat PyInstaller: `pip3 install pyinstaller`.

- **Launcher (fără PyInstaller):** dublu-click pe `Converter Imagini.command` din folderul proiectului (poate apărea o fereastră de terminal).

- **Din Terminal (build manual):**

```bash
chmod +x build_app.sh
./build_app.sh
```

Aplicația „Converter Imagini.app” va fi construită și copiată pe Desktop (pe macOS).

## Utilizare

1. Alege **Selectie poze** sau **Selectie folder**.
2. Dacă ai ales folder, poți bifa **Include subfoldere**.
3. Apasă **Deschide…** și selectează fișierele sau folderul.
4. Alege **Format iesire** (PNG, JPEG, WebP, etc.).
5. Apasă **Converteste**. Fișierele convertite apar în subfolderul `converted/` lângă fiecare imagine originală.

## Licență

Proiect open source. Poți adăuga un fișier `LICENSE` în repo (ex. MIT, GPL) după preferință.
