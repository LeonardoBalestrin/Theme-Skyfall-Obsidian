# Skyfall — Obsidian theme

A visual theme inspired by the **Livro Básico** and **Códice de Aventuras**
sourcebooks of *Skyfall RPG* (Pedro Coimbra & Sílvia Sala, CZ Games): aged
parchment, bold display headings, full-width table headers, and
category-colored callout blocks, echoing the book's layout.

![Theme preview](screenshot.png)

## Installation

### From Obsidian (Community Themes)
`Settings → Appearance → Themes → Browse` and search for **Skyfall**.

### Manual
1. Download or `git clone` this repository.
2. Copy `theme.css` and `manifest.json` into `<your-vault>/.obsidian/themes/Skyfall/`.
3. In `Settings → Appearance → Community theme`, pick **Skyfall**.
4. For the look closest to the book (light parchment), set `Settings → Appearance → Base theme` to **Moonstone**. A dark variant is included too.

## What the theme covers

- Typography: **Cinzel** (headings) + **EB Garamond** (body text), embedded as base64 (Obsidian's Content Security Policy blocks remote `@import` stylesheets, so the fonts ship inside the theme).
- Tables with a solid colored header row and light zebra striping.
- `inline code` renders as a colored keyword chip (like the book's damage/condition tags: `ELÉTRICO`, `MACHUCADO`, `PERFURANTE`...).
- Themed callouts: `[!regra]` (rule), `[!ameaca]` (threat), `[!aventura]` (adventure), `[!lore]`, `[!talento]` (talent), `[!exemplo]` (table-talk example) — native Obsidian callout types (`note`, `tip`, `warning`...) are mapped to the same palette.
- Ornamental diamond `---` divider, italic epigraph-style blockquotes, golden `==highlight==`.
- Optional color scoping per note or per block (`sf-purple`, `sf-maroon`, `sf-teal`, `sf-navy`, `sf-gold`, `sf-mono` classes, or any hex via `style="--sf-accent:#..."`).

## License

[MIT](LICENSE) for the CSS in this repository. The theme loads the fonts
Cinzel and EB Garamond from Google Fonts, licensed under the
[SIL Open Font License 1.1](https://scripts.sil.org/OFL).

This theme is a visual homage and does not reuse any graphic asset or
proprietary font from *Skyfall RPG* — the Northwest and Adobe Garamond Pro
fonts used in the original book are commercial and are not redistributed here.

---

## Em português

Tema visual inspirado no **Livro Básico** e no **Códice de Aventuras** de
*Skyfall RPG*: papel envelhecido, títulos grandes em caixa alta, tabelas com
cabeçalho cheio e blocos (callouts) coloridos por categoria, imitando a
identidade visual do livro.

### Instalação

**Pelo Obsidian (Community Themes):** `Configurações → Aparência → Temas →
Procurar` e busque por **Skyfall**.

**Manual:**
1. Baixe este repositório (ou clone com `git clone`).
2. Copie `theme.css` e `manifest.json` para `<seu-cofre>/.obsidian/themes/Skyfall/`.
3. Em `Configurações → Aparência → Tema de comunidade`, escolha **Skyfall**.
4. Para o visual mais fiel ao papel do livro, deixe a base em **Moonstone**
   (claro) em `Configurações → Aparência → Tema base`. O tema também tem uma
   variante escura própria.

### O que o tema cobre

- Tipografia: **Cinzel** (títulos) + **EB Garamond** (texto corrido), embutidas em base64 (o Obsidian bloqueia `@import` remoto por política de segurança, então as fontes vêm dentro do próprio tema).
- Tabelas com cabeçalho cheio e zebrado leve.
- `código inline` vira etiqueta colorida (como os descritores do livro:
  `ELÉTRICO`, `MACHUCADO`, `PERFURANTE`...).
- Callouts temáticos: `[!regra]`, `[!ameaca]`, `[!aventura]`, `[!lore]`,
  `[!talento]`, `[!exemplo]` — e os tipos nativos do Obsidian já saem no tom certo.
- Divisor `---` em losangos, citações em caixa itálica, `==grifo==` dourado.
- Sistema de cores opcional por nota ou por trecho (classes `sf-purple`,
  `sf-maroon`, `sf-teal`, `sf-navy`, `sf-gold`, `sf-mono`, ou qualquer hex via
  `style="--sf-accent:#..."`).

### Arquivos

- `theme-base.css` — o CSS "fonte", editável (cores, tipografia, callouts, tabelas...).
- `fonts-embedded.css` — Cinzel + EB Garamond em base64 (Google Fonts, SIL OFL).
- `theme.css` — gerado por `build.py` (header + fontes + theme-base). **É este arquivo que o Obsidian lê.**
- `manifest.json` — metadados do tema (nome, versão, autor).
- `preview.html` — página de teste standalone para visualizar mudanças sem abrir o Obsidian.
- `build.py` — script que remonta `theme.css` depois de editar `theme-base.css`.
- `screenshot.png` — imagem usada na listagem do tema.

### Para editar o tema

1. Edite `theme-base.css` (cores no topo, em `--sf-purple`, `--sf-maroon`, `--sf-teal`,
   `--sf-navy`, `--sf-gold`, etc.).
2. Rode:
   ```
   python build.py
   ```
3. Copie o `theme.css` atualizado para a pasta do tema no seu cofre e recarregue
   o Obsidian (`Configurações → Aparência → recarregar temas`, ou reabra o cofre).
