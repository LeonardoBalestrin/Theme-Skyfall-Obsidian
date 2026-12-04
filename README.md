# Skyfall — tema para Obsidian

Tema visual inspirado no **Livro Básico** e no **Códice de Aventuras** de
*Skyfall RPG* (Pedro Coimbra & Sílvia Sala, CZ Games): papel envelhecido,
títulos grandes em caixa alta, tabelas com cabeçalho cheio e blocos (callouts)
coloridos por categoria, imitando a identidade visual do livro.

![Prévia do tema](screenshot.png)

## Instalação

### Pelo Obsidian (Community Themes), se já aceito na lojinha
`Configurações → Aparência → Temas → Procurar` e busque por **Skyfall**.

### Manual
1. Baixe este repositório (ou clone com `git clone`).
2. Copie `theme.css` e `manifest.json` para `<seu-cofre>/.obsidian/themes/Skyfall/`.
3. Em `Configurações → Aparência → Tema de comunidade`, escolha **Skyfall**.
4. Para o visual mais fiel ao papel do livro, deixe a base em **Moonstone** (claro)
   em `Configurações → Aparência → Tema base`. O tema também tem uma variante
   escura própria.

## O que o tema cobre

- Tipografia: **Cinzel** (títulos) + **EB Garamond** (texto corrido), embutidas
  em base64 — funciona offline.
- Tabelas com cabeçalho cheio e zebrado leve.
- `código inline` vira etiqueta colorida (como os descritores do livro:
  `ELÉTRICO`, `MACHUCADO`, `PERFURANTE`...).
- Callouts temáticos: `[!regra]`, `[!ameaca]`, `[!aventura]`, `[!lore]`,
  `[!talento]`, `[!exemplo]` — e os tipos nativos do Obsidian já saem no tom certo.
- Divisor `---` em losangos, citações em caixa itálica, `==grifo==` dourado.
- Sistema de cores opcional por nota ou por trecho (classes `sf-purple`,
  `sf-maroon`, `sf-teal`, `sf-navy`, `sf-gold`, `sf-mono`, ou qualquer hex via
  `style="--sf-accent:#..."`).

## Arquivos

- `theme-base.css` — o CSS "fonte", editável (cores, tipografia, callouts, tabelas...).
- `fonts-embedded.css` — Cinzel + EB Garamond em base64 (Google Fonts, SIL OFL).
- `theme.css` — gerado por `build.py` (header + fonts + theme-base). **É este arquivo que o Obsidian lê.**
- `manifest.json` — metadados do tema (nome, versão, autor).
- `preview.html` — página de teste standalone para visualizar mudanças sem abrir o Obsidian.
- `build.py` — script que remonta `theme.css` depois de editar `theme-base.css`.
- `screenshot.png` — imagem usada na listagem do tema.

## Para editar o tema

1. Edite `theme-base.css` (cores no topo, em `--sf-purple`, `--sf-maroon`, `--sf-teal`,
   `--sf-navy`, `--sf-gold`, etc.).
2. Rode:
   ```
   python build.py
   ```
3. Copie o `theme.css` atualizado para a pasta do tema no seu cofre e recarregue
   o Obsidian (`Configurações → Aparência → recarregar temas`, ou reabra o cofre).

## Licença

[MIT](LICENSE) para o CSS deste repositório. As fontes embutidas (Cinzel e
EB Garamond) são do Google Fonts, licenciadas sob a
[SIL Open Font License 1.1](https://scripts.sil.org/OFL).

Este tema é uma homenagem visual e não reutiliza nenhum asset gráfico ou fonte
proprietária de *Skyfall RPG* — a Northwest e a Adobe Garamond Pro usadas no
livro original são fontes pagas e não são redistribuídas aqui.
