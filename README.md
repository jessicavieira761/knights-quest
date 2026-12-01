# 🏰 Knight's Quest

Projeto acadêmico de desenvolvimento de um jogo 2D utilizando **Python** e **Pygame Zero**, baseado no projeto *Knight's Quest* do livro ***Beginner's Step-by-Step Coding Course: Learn Computer Programming the Easy Way***(DK).

O objetivo do jogo é controlar um cavaleiro que precisa explorar uma masmorra, coletar todas as chaves espalhadas pelo mapa e encontrar a porta de saída, evitando ser capturado pelos guardas.

---

## 📁 Organização do repositório

```text
knights-quest/
├── README.md
├── versao-original/
│   ├── quest.py
│   └── images/
└── versao-alterada/
    ├── quest.py
    └── images/
```

O repositório contém duas versões do projeto:

1. **Versão original**  
   Contém o jogo desenvolvido originalmente a partir das instruções do livro, sem as modificações realizadas para este trabalho.

2. **Versão alterada**  
   Contém melhorias implementadas para tornar o jogo mais dinâmico, desafiador e interativo.

---

## 🚀 Melhorias implementadas

As seguintes funcionalidades foram adicionadas ou aprimoradas na versão modificada:

- **Controle de estados da partida:** organização do fluxo em **aguardando início**, **em andamento**, **pausado** e **finalizado**, permitindo iniciar o jogo quando desejado sem começar automaticamente ao abrir o código.
- **Pausa e retomada:** possibilidade de pausar e continuar a partida a qualquer momento durante o jogo pressionando a tecla <kbd>P</kbd>.
- **Reinício de partida:** possibilidade de reiniciar o jogo pressionando a tecla <kbd>R</kbd> na tela final (vitória ou derrota).
- **Mais guardas:** aumento para cinco guardas no mapa, elevando o nível de desafio.
- **Mais chaves:** ampliação para quatro chaves espalhadas pela masmorra, exigindo maior exploração.
- **Sistema de vidas:** o jogador começa com três vidas e perde uma ao colidir com um guarda, retornando à posição inicial caso ainda tenha vidas restantes.
- **HUD e cronômetro:** exibição na tela das chaves coletadas, vidas restantes e tempo decorrido durante a partida em andamento.
- **Movimentação dos guardas:** busca de direções que se aproximam do jogador e uso de rotas alternativas quando o caminho direto está bloqueado por paredes.

---

## 🎮 Controles

- **Iniciar partida (na tela inicial):** qualquer tecla.
- **Mover o cavaleiro:** setas do teclado (<kbd>↑</kbd> <kbd>↓</kbd> <kbd>←</kbd> <kbd>→</kbd>).
- **Pausar / Continuar:** tecla <kbd>P</kbd>.
- **Reiniciar (na tela final):** tecla <kbd>R</kbd>.

---

## 🛠️ Tecnologias utilizadas

* **Python**
* **Pygame Zero**

---

## 📌 Sobre o projeto

O desenvolvimento teve como ponto de partida o projeto *Knight's Quest* apresentado no livro ***Beginner's Step-by-Step Coding Course*** (DK). A partir da versão original, foram realizadas modificações e implementadas novas funcionalidades, aplicando conceitos de:
* Lógica de programação e máquina de estados
* Funções, listas e coordenadas em grade
* Estruturas condicionais e de repetição
* Manipulação de eventos do teclado e temporizadores
