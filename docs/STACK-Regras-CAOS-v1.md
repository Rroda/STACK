# STACK — Regras do protótipo CAOS

**4 jogadores · 1 dado de seis lados · até 6 rodadas · sem aplicativo**

Invada setores rivais para roubar ou destruir servidores. Direcione a STACK contra outro jogador, mas cuidado com o calor da rede: se o conflito sair do controle, ela ataca todos os racks. No fim, vence quem ainda tiver mais servidores.

## Preparação

1. Cada jogador escolhe uma cor, coloca a miniatura na base correspondente e recebe **2 servidores no seu rack**.
2. Coloque **1 servidor neutro na baia do meio de cada setor**, totalizando **12 servidores** entre o tabuleiro e os racks. As outras baias começam vazias e funcionam como pontos de acesso ao rack do setor.
3. Coloque **3 marcadores de vida** na STACK. Separe um marcador de **Alvo**, quatro de **Escudo** e um espaço para os servidores destruídos. Use uma anotação ou um dado separado para registrar o **Calor** de 0 a 4. Ele começa em 0.
4. Sorteie o primeiro jogador e siga em sentido horário. Cada rodada tem um turno para cada jogador e uma ação da STACK, enquanto ela estiver ativa. Na rodada seguinte, começa o jogador à esquerda de quem abriu a anterior.

## Como chegar aos alvos

Use o [tabuleiro com as casas do anel revisadas](../tabuleiro/arte/stack-tabuleiro-casas-revisadas.svg). Cada casa quadrada, plataforma com contorno ou círculo de parada vale um passo. A faixa prateada liga as casas.

- A **quarta casa** a partir da base tem setas. Dali, você pode virar pelo anel ou seguir reto. A **sexta casa** em linha reta é o círculo azul grande onde se ataca a STACK.
- Cada trecho do anel entre duas casas com setas tem **três baias**. Pela ordem em que aparecem no anel, ligue o primeiro círculo prateado à primeira baia, o quadrado violeta à baia do meio e o segundo círculo prateado à última baia. Use tirinhas de papel para mostrar essas conexões provisórias. Entrar ou sair de uma baia custa um passo.
- Para identificar o dono de cada setor sem alterar a arte, marque o trecho entre uma base e a próxima base **no sentido horário** com a cor da base de onde o trecho começa. As três baias daquele trecho dão acesso ao rack dessa cor.

## Seu turno

Role o dado e ande **até** o número de casas que saiu. Pode parar antes ou ficar onde está. As miniaturas podem passar e parar na mesma casa. Ao terminar, faça **uma ação** que sua posição permita. Também pode passar sem agir.

| Onde você parou | Ações disponíveis |
| --- | --- |
| Baia com servidor neutro | **Capturar.** Leve a peça para o seu rack. |
| Qualquer baia de um setor rival | **Invadir.** Dispute um servidor do rack daquela cor. Se a baia ainda tiver o servidor neutro, escolha entre capturá-lo ou invadir. |
| Sua base ou uma baia do seu setor | **Proteger.** Coloque um escudo no seu rack. Cada rack pode ter apenas um escudo por vez. |
| Quadrado violeta no anel | **Redirecionar.** Coloque ou mova o marcador de Alvo para o rack de um rival que ainda tenha servidor. Some 1 ao Calor. Só use enquanto a STACK estiver ativa. |
| Círculo azul grande perto do centro | **Atacar a STACK.** Retire 1 de seus 3 pontos de vida. |
| Outra casa | Use a posição para preparar sua próxima jogada. |

### Invasão, roubo e destruição

1. Só invada um rack que tenha servidor. Se a STACK estiver ativa, some **1 ao Calor** quando declarar a invasão. A tentativa conta mesmo se for bloqueada.
2. Se o defensor tiver um **Escudo**, remova o escudo e encerre a invasão. Caso contrário, atacante e defensor rolam o dado uma vez cada. O defensor pode reagir de onde estiver no mapa.
3. Se o atacante tirar **mais** que o defensor, escolha um servidor daquele rack e decida o que fazer com ele. **Empate favorece o defensor**.
   - **Roubar:** mova o servidor do rack rival para o seu.
   - **Destruir:** tire o servidor da partida. Enquanto a STACK estiver ativa, você pode mover o marcador de Alvo para qualquer rack rival que ainda tenha servidor, inclusive o que acabou de atacar. Ao fazer isso, some **mais 1 ao Calor**.

Um jogador que ficou com o rack vazio continua na partida. Pode capturar servidores neutros ou roubar um rival para voltar à disputa.

## Turno da STACK

A STACK age uma vez, depois dos quatro jogadores. **Calor 4 significa ataque geral.** O Calor fica no máximo em 4 até que a IA aja.

- **Calor de 0 a 3 — ataque dirigido.** A STACK ataca o rack com o marcador de Alvo. Se ele estiver vazio ou sem marcador, ataca quem tiver mais servidores. Em empate, sorteie entre os empatados.
- **Calor 4 — ataque geral.** Cada rack com servidor sofre **um ataque**, inclusive o de quem provocou a sobrecarga. Resolva os ataques sobre todos os racks que tinham servidor no início da ação.

**Resultado de um ataque da STACK:** descarte o escudo do rack, se houver. Se estiver desprotegido, o dono escolhe um servidor do próprio rack para retirar da partida. A STACK não precisa rolar dado.

Depois do ataque, retire o marcador de Alvo e zere o Calor. Se a STACK já tiver perdido o último ponto de vida, ela não age e descarte imediatamente o Alvo e o Calor. Invasões e destruições entre jogadores continuam até o fim da rodada.

## Fim da partida

A partida termina **ao fim da rodada em que a STACK cair** ou **após a sexta rodada**, o que acontecer primeiro. Se ela estiver ativa na sexta rodada, ainda resolve seu último ataque.

Cada servidor no rack vale **1 ponto**. Vence quem tiver mais. Em empate, os empatados dividem a vitória. Se todos terminarem com o rack vazio e a STACK ainda estiver ativa, a STACK vence. Se todos estiverem com o rack vazio e a STACK tiver caído, a partida termina sem vencedor.

## Exemplo de uma rodada que vira

1. O Azul invade o Laranja, vence a rolagem e **rouba** um servidor. O Azul passa de 2 para 3, o Laranja fica com 1 e o Calor vai a 1.
2. O Ciano para num quadrado violeta e marca o **Azul** como Alvo. O Calor vai a 2.
3. O Laranja invade o Ciano. Vence e decide **destruir** um servidor. O Calor vai a 3 pela invasão. Ele tem uma escolha: **deixar o Azul como alvo único** ou mover o Alvo para outro rival com servidor. Se mover, o Calor vai a 4 e a STACK vai atacar todos.
4. O Magenta pode se proteger se estiver num ponto de defesa. No fim da rodada, a STACK aplica o ataque conforme o Calor. O Azul pode perder o servidor que acabou de roubar.

## O que testar antes de acrescentar cartas

Observe se roubar aumenta a disputa, se faz sentido destruir em vez de ficar com o servidor e se o ataque geral acontece com frequência suficiente para ameaçar todos. Comece com os números deste manual. Se a mesa raramente provocar um ataque geral, a primeira variação é testar o limite de Calor em **3**.

As futuras cartas de habilidade, ferramenta e regra podem interferir em passos específicos desse turno. Uma ferramenta pode revelar proteção, uma regra pode bloquear uma rota e uma reação pode trocar o Alvo. O primeiro teste de CAOS usa as ações acima para verificar se o conflito já funciona com dado, peças e marcadores.
