# Marca do Faros

O símbolo é uma estilização livre do Farol de Alexandria em três blocos chapados, vistos de frente: base quadrada, meio octogonal e topo cilíndrico, com o fogo em cima. De frente, o octógono e o cilindro aparecem como blocos lisos; o desenho busca a silhueta, não a reconstrução. A palavra é "Faros" em Inter Display SemiBold, convertida em curvas.

## Arquivos

| Arquivo | Para quê |
|---|---|
| `svg/faros-simbolo.svg` | símbolo em `currentColor` (herda a cor do texto ao redor) |
| `svg/faros-simbolo-preto.svg`, `svg/faros-simbolo-branco.svg` | símbolo em uma cor, fundo transparente |
| `svg/faros-logo.svg`, `-preto`, `-branco` | símbolo com a palavra, horizontal |
| `svg/faros-perfil.svg` | foto de perfil: branco sobre preto, margem de 20% para o recorte redondo |
| `svg/favicon.svg` | ícone do site |
| `svg/github-social.svg` | prévia social do repositório |
| `png/x-perfil-400.png` | foto de perfil do X (400 × 400) |
| `png/bluesky-perfil-1000.png` | foto de perfil do Bluesky (1000 × 1000; o Bluesky não publica um tamanho oficial, e este é o mais recomendado) |
| `png/github-perfil-500.png` | foto da organização no GitHub (500 × 500) |
| `png/github-social-1280x640.png` | Settings → Social preview do repositório (1280 × 640) |
| `svg/favicon-16.svg`, `png/favicon-16.png` | ícone de 16 px: versão simplificada, sem as frestas entre os blocos (que viram ruído nesse tamanho) |
| `png/favicon-32.png`, `png/apple-touch-icon-180.png` | ícones do site |
| `svg/capa.svg`, `png/capa-x-1500x500.png`, `png/capa-bluesky-3000x1000.png` | capa do X e do Bluesky: a torre com um facho que acende uma malha de pontos; sem texto; canto inferior esquerdo livre para a foto de perfil (gerada por `gerar_capa.py`) |
| `png/simbolo-preto-512.png`, `png/simbolo-branco-512.png`, `png/logo-preto-1200.png`, `png/logo-branco-1200.png` | uso geral, fundo transparente |

## Cores

- Preto `#000000` e branco `#FFFFFF` (desde 02/12/2026; a primeira versão usava azul-marinho `#0E2340` e creme `#F2E3BF`)
- Em uma cor: preto no branco ou branco no preto. O símbolo foi desenhado numa grade de 64 unidades, com as bordas horizontais em coordenadas pares, para ficar nítido em 32 px.

## Uso

- Não distorça, não gire e não adicione efeitos (sombra, contorno, degradê).
- Deixe em volta um espaço livre de pelo menos a largura do topo da torre.
- Abaixo de 24 px, use só o símbolo, sem a palavra; em 16 px, use `favicon-16`.

## Origem

Desenho geométrico próprio, feito em 02/12/2026. A forma vem da descrição histórica do farol, como aparece em fontes antigas e nas moedas romanas de Alexandria (domínio público). Nenhuma reconstrução moderna, foto ou logo de terceiros foi copiada ou decalcada. Os arquivos saem de `gerar_marca.py` (`python marca/gerar_marca.py`; precisa de fontTools, rsvg-convert e da fonte Inter Display SemiBold).

## Licença

- Símbolo, logo e imagens (`svg/`, `png/`): Copyright © 2026 L. Z. C. e as pessoas que contribuíram, sob [CC BY 4.0](../LICENSE-docs) ([texto oficial](https://creativecommons.org/licenses/by/4.0/legalcode)). A licença cobre o direito autoral do desenho e não licencia direitos de marca (seção 2(b)(2) da CC BY 4.0): ela não autoriza usar o nome ou o logo de um jeito que sugira que o Faros fez, conferiu ou apoia algo que não fez.
- `gerar_marca.py`: Apache-2.0 ([LICENSE](../LICENSE)).
- Fonte da palavra: [Inter](https://github.com/rsms/inter), de Rasmus Andersson, sob a SIL Open Font License 1.1. A OFL permite usar a fonte em logos; os SVG trazem só as curvas das letras, não o arquivo da fonte.
