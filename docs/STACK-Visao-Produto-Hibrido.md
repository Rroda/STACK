# STACK — Visão do produto híbrido

**Data:** 30/11/2026 · **Estado:** conceito inicial, sujeito a testes.

## Direção aprovada

STACK será um jogo de tabuleiro físico com aplicativo móvel atuando como mestre digital. A primeira versão usará um único celular compartilhado por partida. A caixa terá NFC para facilitar a abertura do aplicativo. A experiência deve ser acessível, com poucas regras para memorizar e foco nas peças e na interação presencial.

## Integração físico-digital

O aplicativo orienta a preparação, identifica o jogador da vez, apresenta ações permitidas e recebe confirmações manuais das ações físicas. A cada turno poderá apresentar um evento, alerta ou nenhum acontecimento adicional. O dado físico continua sendo uma opção; sua substituição por sorteio digital será avaliada em testes. Alertas devem ser claros, com efeitos audiovisuais opcionais. O aplicativo não detecta automaticamente as peças.

## Entrada pela embalagem

Proposta técnica: tag NFC NTAG213 com URL HTTPS estável, Universal Links (iOS) e Android App Links. Se instalado, o aplicativo poderá abrir mediante as condições e confirmações do sistema operacional; caso contrário, a URL apresenta opções de instalação ou versão web, se disponível. QR Code como alternativa recomendada. Validar leitura na embalagem final e em diferentes aparelhos. Não usar a tag como mecanismo de autenticação ou proteção anticópia.

## Escopo inicial do aplicativo

- Preparação e seleção dos jogadores; começar com quatro, conforme protótipo CAOS.
- Controle de turnos e rodadas, registro manual de ações e estado da partida.
- Motor de regras separado da interface; eventos e alertas com parâmetros configuráveis.
- Exibição de resultados e encerramento da partida.
- Recomendações a validar: funcionamento offline após instalação, sem cadastro obrigatório nem assinatura, retomada de partida e meta de aprendizado em cinco minutos.

## Compatibilidade com o protótipo existente

O manual [CAOS v1](STACK-Regras-CAOS-v1.md) permanece intacto como referência de teste físico: quatro jogadores, dado de seis lados, até seis rodadas e ação da IA central ao final de cada rodada. A proposta híbrida introduz avaliação de eventos por turno, mas ainda não define se eles substituem ou complementam a ação de fim de rodada. Preservar o equilíbrio do calor, escudos, servidores e ataques até validar mudanças. Inteligência adaptativa é uma possibilidade futura, não requisito do primeiro protótipo digital.

## Próximos passos

1. Testar o CAOS físico e identificar quais controles o aplicativo deve assumir.
2. Definir o fluxo de turno híbrido e os gatilhos de eventos, sem duplicar penalidades.
3. Prototipar telas e motor de regras local; testar com jogadores iniciantes.
4. Validar NFC, QR Code e distribuição para iOS e Android.

## Decisões pendentes

Tecnologia do aplicativo, domínio, distribuição, número variável de jogadores, frequência e efeitos dos eventos, uso de dado digital e eventual versão web. Nenhuma implementação ou alteração nas regras vigentes é realizada por este documento.
