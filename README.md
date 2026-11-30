# STACK

Jogo de tabuleiro em desenvolvimento para quatro jogadores. Cada jogador controla uma IA e disputa os servidores da rede. No protótipo CAOS, é possível roubar ou destruir servidores rivais e redirecionar os ataques da STACK, a IA central.

![Tabuleiro em cruz com as casas revisadas](tabuleiro/arte/stack-tabuleiro-casas-previa.png)

## Primeiro teste de mesa

1. Leia as [regras do protótipo CAOS](docs/STACK-Regras-CAOS-v1.md). Tenha um dado de seis lados, quatro peças de jogador, doze servidores e fichas para o núcleo, escudos e alvo.
2. Use a [arte atual do tabuleiro](tabuleiro/arte/stack-tabuleiro-casas-revisadas.svg) como referência para as casas e bifurcações. Siga o manual para marcar as ligações provisórias das baias ao anel.
3. Se já tiver impresso uma das provas, use [este detalhe do cruzamento](tabuleiro/arte/stack-cruzamento-azul.png) para reproduzir as casas do anel na cópia de teste. Os PDFs disponíveis abaixo foram preparados antes dessa revisão.

## Arquivos do projeto

| Área | Conteúdo |
| --- | --- |
| [Regras](docs/) | Manual CAOS e versão básica para comparação em testes de mesa. |
| [Tabuleiro](tabuleiro/) | Arte vetorial revisada, prévias, contorno e arquivos para impressão. |
| [Cartas](cartas/) | Dez cartas de combate, ilustrações originais e verso comum. |
| [Modelos 3D](modelos-3d/) | Quatro perfis SVG da base, rack e módulos em STL, vistas ortográficas para o Tripo e conceito do núcleo. |
| [Identidade](identidade/) | Logotipo futurista aprovado. |

## Impressão e fabricação

- **Tabuleiro em papel.** [Prova reduzida em quatro folhas A4](tabuleiro/impressao/stack-prototipo-laser-4-a4.pdf) ou [prova em tamanho real em doze folhas A4](tabuleiro/impressao/stack-75cm-12-a4.pdf). As duas usam a arte anterior à revisão do anel. A cruz em tamanho real mede aproximadamente **75 × 74,1 cm**.
- **Cartas.** O [PDF A4 frente e verso](cartas/stack-combate-a4-frente-e-verso.pdf) tem dez cartas de **63 × 88 mm**. Imprima a 100%, virando pela borda longa. As cartas foram feitas para o ensaio de combate anterior. O protótipo CAOS é jogável só com dado, peças e marcadores.
- **Base 3D.** Os [quatro SVGs](modelos-3d/base/) compartilham a origem e têm encaixes nominais com folga zero. Confira o tamanho das peças na mesa de impressão e ajuste a folga antes de extrudar no Fusion. A abertura central provisória mede **120 mm**.
- **Rack.** Os [arquivos STL e as vistas multiângulo](modelos-3d/rack/) vêm da mesma geometria. Os encaixes foram verificados digitalmente. Falta uma prova física com o filamento escolhido.
- **Gráfica.** O [pedido de orçamento](tabuleiro/impressao/stack-pedido-de-orcamento.md) e o [contorno de referência](tabuleiro/impressao/stack-contorno-referencia-75cm.svg) servem para cotação. Faca de corte, sangria e dobras dependem do fornecedor.
