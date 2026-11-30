# STACK — Regras do protótipo

**4 jogadores · 1 dado de seis lados · sem aplicativo**

Cada jogador controla uma IA. As quatro disputam servidores e enfrentam a STACK, a IA no centro do tabuleiro. Para alguém vencer, o grupo precisa derrubar a STACK. Entre os jogadores, vence quem tiver capturado mais servidores.

## 1. Preparação

- Cada jogador escolhe uma cor e coloca sua miniatura na base correspondente, na ponta da cruz.
- Coloque **um servidor em cada uma das 12 baias**. As três baias de cada setor ficam perto de uma base, mas todos os servidores começam livres. Cada jogador começa com o rack vazio.
- Coloque **3 marcadores de vida** perto da STACK. O marcador pode ser uma ficha de papel. Os anéis impressos ficam no tabuleiro.
- Separe uma ficha violeta para indicar qual servidor está bloqueado pela STACK.
- Sorteie o primeiro jogador e siga em sentido horário. Conte uma rodada cada vez que os quatro jogadores e a STACK tiverem jogado.

## 2. Como ler o mapa

Use a versão [com as casas do anel revisadas](../tabuleiro/arte/stack-tabuleiro-casas-revisadas.svg). Cada passo leva de uma casa até a próxima pela trilha.

| Elemento | Como usar |
| --- | --- |
| Base colorida | É onde sua IA começa. A base não conta como um passo ao sair. |
| Casa quadrada no braço | É uma parada de movimento. |
| Casa com setas | É a quarta casa saindo de cada base. Você pode seguir reto ou virar para um dos lados pelo anel prateado. |
| Plataforma ou círculo prateado do anel | Cada plataforma e cada círculo são uma casa inteira. A faixa entre elas é a trilha. |
| Quadrado violeta no anel | É uma casa de passagem no jogo básico. Com o módulo de cartas, também é um ponto de instalação. |
| Círculo azul grande junto aos anéis violetas | Pare aqui para atacar a STACK. É a sexta casa saindo em linha reta da base. |
| Baia de servidor | Entre pela ligação correspondente e pare na baia para capturar o servidor. A baia conta como uma casa. |

### Como ligar as baias ao anel neste teste

Em cada um dos quatro trechos do anel **entre duas casas com setas**, há dois círculos prateados e um quadrado violeta. As três baias daquele trecho ganham uma conexão cada. Use uma tirinha de papel ou uma linha a lápis sobre a cópia de teste:

1. Olhe o trecho no sentido horário. Ligue o **primeiro círculo prateado** à **primeira baia** daquele trecho.
2. Ligue o **quadrado violeta** à **baia do meio**.
3. Ligue o **segundo círculo prateado** à **última baia**.

Cada ligação vale **um passo** nos dois sentidos. Uma baia é um desvio com entrada e saída pelo mesmo ponto. O núcleo com o logotipo, as faixas violetas e os circuitos finos do fundo são elementos da arte.

## 3. Seu turno

1. **Role o dado.** O resultado é o máximo de passos que você pode dar. Você pode parar antes, inclusive ficar na casa onde já está.
2. **Mova sua IA.** Conte um passo por ligação e escolha sua direção quando houver uma bifurcação. No teste básico, as IAs podem passar umas pelas outras e até ocupar a mesma casa.
3. **Faça uma ação na casa onde terminar.** Você pode capturar um servidor, atacar a STACK ou usar uma instalação se estiver jogando com o módulo de cartas. Uma casa comum serve para se posicionar.
4. **Passe a vez.** O jogador seguinte só rola depois que você terminar a ação.

### Capturar um servidor

Termine seu movimento numa baia com um servidor presente e sem a ficha de bloqueio. Pegue a peça e coloque no seu rack. Capturar usa sua ação do turno. O servidor vale **1 ponto** e fica com você até o fim da partida. A baia vazia continua sendo uma casa.

### Atacar a STACK

Termine seu movimento em qualquer um dos quatro **círculos azuis grandes junto ao núcleo** e gaste sua ação para causar **1 ponto de dano**. Retire um marcador de vida. O dado serve para mover. O ataque básico acerta automaticamente.

Se você já estiver no círculo azul no início do turno, pode ficar ali e usar sua ação para atacar de novo. Isso consome sua oportunidade de capturar um servidor naquele turno. Quando o último marcador sair, aplique a condição de vitória imediatamente.

## 4. Turno da STACK

Depois que os quatro jogadores jogarem, retire a ficha de bloqueio do turno anterior. Sorteie uma baia que ainda tenha servidor e coloque a ficha violeta nela. Para sortear sem aplicativo, numere as baias em papéis e ignore os papéis das baias vazias. Se todas estiverem vazias, pule o bloqueio.

Na próxima rodada, a baia bloqueada continua acessível para movimento, mas o servidor não pode ser capturado. Ao fim da rodada, a STACK faz um novo sorteio. Ela pode bloquear a mesma baia duas vezes seguidas.

## 5. Fim da partida

- **Se a STACK perder os três pontos de vida**, a partida acaba na hora. Conte os servidores nos racks. Quem tiver mais vence. Em caso de empate, os jogadores empatados dividem a vitória.
- **Se a STACK ainda tiver vida ao fim da sexta rodada**, ela vence e os quatro jogadores perdem. Ainda dá para derrubá-la durante o último turno dos jogadores dessa rodada.

## 6. Exemplo do nosso teste

Você começa na **base azul**, tira **6** e anda reto. No quarto passo passa pela casa com as setas. No quinto chega à última casa quadrada. No sexto para no círculo junto ao núcleo. Você ataca e tira **1 dos 3 marcadores**. A STACK fica com **2 pontos de vida**. Seu rack ainda está vazio.

O **Ciano** também tira **6**. Anda quatro casas até a bifurcação e vira pelo anel em direção ao Azul. No quinto passo para na plataforma prateada e no sexto chega ao próximo círculo prateado. Vocês estão em casas diferentes. O Ciano não atacou a STACK e ela continua com **2 pontos de vida**. Agora o Laranja joga.

## 7. Módulo opcional de cartas

Jogue a primeira partida com as regras acima. Para o teste seguinte, use os quatro efeitos abaixo escritos à mão. Esta é uma proposta inicial para experimentar o painel e as decisões da IA.

**Painel da IA.** Cada jogador tem um encaixe para **habilidade** e um para **ferramenta**. Começa com os encaixes vazios. Em uma casa de instalação, pode gastar sua ação para instalar uma carta. A carta fica aberta e pode ser usada uma vez por turno quando sua condição for atendida.

- **Habilidade — Replanejar.** Depois de ter uma ligação vetada, se escolher outra saída, ganhe **1 passo adicional** para completar o desvio.
- **Ferramenta — Sensor de Rede.** Uma vez no seu turno, marque um servidor em uma baia ligada à sua casa. Se fizer uma disputa por esse servidor no mesmo turno com a carta Sondagem, some **1** ao ATQ. Apague a marca no fim do turno.
- **Regra — Desvio Forçado.** Uma vez por partida, quando um rival declarar um passo para entrar em uma baia do trecho do anel entre a sua base e a base seguinte em sentido horário, vete aquele passo. A ligação fica indisponível para ele até o fim do turno. Ele pode escolher outra saída e gastar o passo nela. Se não quiser ou não puder desviar, encerra o movimento. Descarte a carta depois de usar.
- **Combate — Sondagem.** Tem **ATQ 2** quando usada para atacar ou **DEF 2** quando usada para defender. O bônus do Sensor vale só para ATQ. Descarte depois de usar.

**Preparação das cartas.** Dê a cada jogador uma cópia de cada um dos quatro efeitos. Sem cartas disponíveis, use os valores básicos abaixo.

**Disputa de baia.** Com este módulo, uma IA pode terminar o turno em uma baia e deixar o servidor no lugar e encerrar seu turno sem capturá-lo. Uma IA rival que chegue à mesma baia pode tentar capturá-lo como ação se a baia estiver desbloqueada e ainda tiver servidor. O ocupante que chegou primeiro defende. Cada lado escolhe ao mesmo tempo se vai jogar Sondagem e depois revela junto. Sem carta, o ATQ é **1** e a DEF é **1**. A captura só acontece se **ATQ for maior que DEF**. Caso contrário, o servidor permanece na baia. A vitória no combate dá o servidor ao atacante. As miniaturas permanecem onde estão. Se houver mais de um rival na baia, defende o rival que chegou primeiro. O combate entre jogadores vale para essa disputa por servidor. O ataque ao núcleo continua usando a regra básica.

**Representação futura no app.** A jogada pode registrar três informações: o próximo passo escolhido, a regra ou ferramenta acionada e o resultado. Exemplo: o rival tentou entrar na baia, Desvio Forçado fechou aquela ligação e o jogador escolheu outra rota.

## 8. O que verificar na primeira mesa

- Se todo mundo consegue contar os passos no braço e no anel sem explicação extra.
- Se os jogadores encontram motivos tanto para capturar servidores quanto para atacar a STACK.
- Se os ataques seguidos do mesmo círculo encerram a partida cedo demais.
- Se o tempo de seis rodadas dá espaço para disputar os 12 servidores.

O anel usado neste manual é o da versão atual, com **uma plataforma antes do próximo círculo prateado** em cada lado da bifurcação. A opção de **duas plataformas** fica para um teste de ritmo depois da primeira partida.
