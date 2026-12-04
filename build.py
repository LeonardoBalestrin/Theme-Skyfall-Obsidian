"""
Reconstroi theme.css a partir de theme-base.css + fonts-embedded.css.

As fontes sao embutidas em base64 (nao via @import) porque o Obsidian
aplica uma Content Security Policy que BLOQUEIA o carregamento de
folhas de estilo remotas (@import de https://fonts.googleapis.com
nao funciona dentro do app, so funciona em um navegador comum).

Rode isto depois de editar theme-base.css (cores, espacamentos etc.)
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
livres Cinzel e EB Garamond (Google Fonts, SIL OFL) como aproximacao
tipografica, embutidas abaixo em base64: o Obsidian bloqueia @import
de folhas de estilo remotas via Content Security Policy, entao as
fontes precisam estar no proprio arquivo para funcionar.
*/

"""

final = header + fonts + "\n\n" + base
(here / "theme.css").write_text(final, encoding="utf-8")
print(f"theme.css gerado: {len(final.encode('utf-8'))} bytes")
