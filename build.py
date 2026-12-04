"""
Reconstroi theme.css a partir de theme-base.css + fonts-embedded.css.
Rode isto depois de editar theme-base.css (cores, espaçamentos etc.)
e depois copie theme.css + manifest.json para a pasta do tema no cofre:
  <cofre>/.obsidian/themes/Skyfall/
"""
import pathlib

here = pathlib.Path(__file__).parent

fonts = (here / "fonts-embedded.css").read_text(encoding="utf-8")
base = (here / "theme-base.css").read_text(encoding="utf-8")

header = """/*
THEME NAME: Skyfall
Tema inspirado visualmente no Livro Basico e no Codice de Aventuras
de Skyfall RPG (Pedro Coimbra & Silvia Sala / CZ Games). Usa as fontes
livres Cinzel e EB Garamond (Google Fonts) como aproximacao tipografica,
embutidas abaixo em base64 para funcionar offline.
*/

"""

final = header + fonts + "\n\n" + base
(here / "theme.css").write_text(final, encoding="utf-8")
print(f"theme.css gerado: {len(final.encode('utf-8'))} bytes")
