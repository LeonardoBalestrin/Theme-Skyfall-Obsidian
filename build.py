"""
Reconstroi theme.css a partir de theme-base.css + fontes (Google Fonts via
@import, para manter o arquivo leve). Rode isto depois de editar
theme-base.css (cores, espaçamentos etc.) e depois copie theme.css +
manifest.json para a pasta do tema no cofre:
  <cofre>/.obsidian/themes/Skyfall/
"""
import pathlib

here = pathlib.Path(__file__).parent

base = (here / "theme-base.css").read_text(encoding="utf-8")

header = """/*
THEME NAME: Skyfall
Tema inspirado visualmente no Livro Basico e no Codice de Aventuras
de Skyfall RPG (Pedro Coimbra & Silvia Sala / CZ Games). Usa as fontes
livres Cinzel e EB Garamond (Google Fonts, SIL OFL) como aproximacao
tipografica, carregadas via @import (precisa de internet na primeira
vez; o navegador/Electron do Obsidian faz cache depois).
*/

@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;900&family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,600&display=swap');

"""

final = header + base
(here / "theme.css").write_text(final, encoding="utf-8")
print(f"theme.css gerado: {len(final.encode('utf-8'))} bytes")
