# Tema Skyfall para Obsidian

Tema visual inspirado no **Livro Básico** e no **Códice de Aventuras** de Skyfall RPG,
para usar no cofre `campanhas RPG`.

## Arquivos

- `theme-base.css` — o CSS "fonte", editável (cores, tipografia, callouts, tabelas...).
- `fonts-embedded.css` — Cinzel + EB Garamond em base64 (Google Fonts, SIL OFL), para o tema funcionar offline.
- `theme.css` — gerado por `build.py` (header + fonts + theme-base). **É este arquivo que o Obsidian lê.**
- `manifest.json` — metadados do tema (nome, versão).
- `preview.html` — página de teste standalone para visualizar mudanças sem abrir o Obsidian.
- `build.py` — script que remonta `theme.css` depois de editar `theme-base.css`.

## Já instalado em

`F:\outras coisas\Obsidian\Campanhas-RPG\campanhas RPG\.obsidian\themes\Skyfall\`
(cópia de `theme.css` + `manifest.json`). O tema foi ativado em `appearance.json`
(`cssTheme: "Skyfall"`, base `moonstone` claro).

## Para editar o tema

1. Edite `theme-base.css` (cores no topo, em `--sf-purple`, `--sf-maroon`, `--sf-teal`,
   `--sf-navy`, `--sf-gold`, etc.).
2. Rode:
   ```powershell
   python build.py
   ```
3. Copie o `theme.css` atualizado para a pasta do tema no cofre:
   ```powershell
   Copy-Item theme.css "F:\outras coisas\Obsidian\Campanhas-RPG\campanhas RPG\.obsidian\themes\Skyfall\theme.css"
   ```
4. No Obsidian: `Ctrl+Shift+I` ou reabra o cofre para recarregar o CSS
   (ou **Config. → Aparência → recarregar temas**).

## Guia de uso (dentro do cofre)

`Skyfall/Guia do Tema Skyfall.md` — exemplos prontos de títulos, tabelas, blocos
de criatura, citações, divisores e etiquetas no estilo do livro.

## Sobre as fontes

O livro usa as fontes pagas **Northwest** (títulos) e **Adobe Garamond Pro** (texto),
que não podem ser redistribuídas. Este tema usa **Cinzel** e **EB Garamond**
(Google Fonts, licença SIL Open Font License) como aproximação visual livre.
