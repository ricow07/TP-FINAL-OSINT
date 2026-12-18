import hashlib, sys, re, zipfile
from pathlib import Path

def analyser(chemin):
    p = Path(chemin)
    if not p.exists():
        print(f"Introuvable : {p}")
        return
    data = p.read_bytes()
    sha256 = hashlib.sha256(data).hexdigest()
    print(f"=== {p.name} ===")
    print(f"Taille  : {len(data)} octets")
    print(f"SHA-256 : {sha256}")

    # Détection de caractères Unicode Tags cachés (U+E0000 - U+E007F)
    texte = data.decode('utf-8', errors='ignore')
    tags = [c for c in texte if 0xE0000 <= ord(c) <= 0xE007F]
    if tags:
        decode = ''.join(chr(ord(c) - 0xE0000) for c in tags if 0xE0020 <= ord(c) <= 0xE007E)
        print(f"[ALERTE] {len(tags)} caractères Unicode Tags détectés : {decode}")
    else:
        print("Unicode Tags : aucun")

    # Détection de texte caché w:vanish dans les .docx
    if p.suffix.lower() == '.docx':
        try:
            with zipfile.ZipFile(p) as z:
                xml = z.read('word/document.xml').decode('utf-8', errors='ignore')
                if 'w:vanish' in xml:
                    print("[ALERTE] Balise w:vanish (texte caché) détectée dans document.xml !")
                else:
                    print("DOCX w:vanish : aucun")
        except Exception as e:
            print(f"Lecture DOCX impossible : {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : py rendu/scripts/analyse_piece.py <fichier>")
    else:
        for arg in sys.argv[1:]:
            analyser(arg)
