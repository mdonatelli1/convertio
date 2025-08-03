import os

from PIL import Image

# Chemin du dossier contenant les images
dossier_source = "chemin/vers/ton/dossier"
dossier_cible = os.path.join(dossier_source, "png_converties")

# Créer le dossier de sortie s’il n’existe pas
os.makedirs(dossier_cible, exist_ok=True)

# Parcourir les fichiers du dossier
for nom_fichier in os.listdir(dossier_source):
    if nom_fichier.lower().endswith(".webp"):
        chemin_source = os.path.join(dossier_source, nom_fichier)

        # Charger l’image
        with Image.open(chemin_source) as image:
            # Convertir en mode RGBA si nécessaire
            if image.mode in ("P", "LA"):
                image = image.convert("RGBA")

            # Nom de sortie avec extension .png
            nom_sortie = os.path.splitext(nom_fichier)[0] + ".png"
            chemin_sortie = os.path.join(dossier_cible, nom_sortie)

            # Enregistrer en PNG (sans perte)
            image.save(chemin_sortie, format="PNG")

print("Conversion terminée.")
