# Restaurante do Luiz

Jogo 3D de gerenciamento de restaurante, jogável no navegador do celular ou do computador. Você é o Luiz: herdou um restaurante pequeno e endividado da família e precisa fazê-lo prosperar capítulo a capítulo — atendendo mesas, levando pratos, contratando equipe, ajustando preços e expandindo o salão.

**Jogar:** abra o `index.html` (ou o link do GitHub Pages, se ativado). Não precisa instalar nada. O progresso fica salvo no aparelho (localStorage), com botão **Continuar**.

## Como jogar

1. Escolha a culinária da casa: **Sushi, Padaria, Chinês, Árabe, Brasileiro, Bar ou Confeitaria** — cada uma muda cardápio, preços, decoração e um toque de mecânica.
2. Ande pelo salão, encoste na mesa para anotar o pedido, espere a cozinha preparar, pegue até **2 pratos** no balcão de mármore e leve até a mesa antes de a paciência do cliente acabar.
3. Servir rápido rende dinheiro e gorjeta; demorar derruba a reputação. Depois, limpe a mesa para o próximo cliente.
4. O restaurante funciona **em tempo real e de forma contínua**: clientes chegam, a equipe trabalha sozinha e os dias fluem sem fechar as portas.

## Controles

- **Celular:** joystick virtual para andar; arrastar fora do joystick gira a **câmera orbital**; pinça dá zoom; botão **Vista** recentra a câmera no Luiz. A câmera acompanha o personagem pelo salão.
- **PC:** WASD/setas para andar, arrastar com o mouse gira a câmera, roda do mouse dá zoom, Q/E giram e R recentra.

## Capítulos

Campanha contínua com história e avanços visíveis no salão:

1. **Reabertura** — reabrir as portas e conquistar os primeiros clientes.
2. **Clientes fiéis** — mais mesas, bancos de couro, decoração da culinária, novos pratos e ajudante de limpeza.
3. **O crítico** — cozinha maior e rápida, garçom contratado e a visita do crítico gastronômico.
4. **Expansão** — a parede lateral abre e a área tracejada vira um salão novo.
5. **Equipe completa** — chef e garçons com prioridades, fila na porta e reservas.
6. **Assinatura da casa** — acabamento premium, pratos assinatura, menu degustação e eventos.

O salão é grande, com mesas bem afastadas e três áreas sinalizadas como **expansão futura** (varanda, promenade e bar/adega) para crescer depois.

## Gerenciamento

No botão **Gerenciar**, sem fechar o restaurante:

- **Preços:** preço por prato, com custo, margem e preço justo visíveis. Preço alto lucra mais, mas reduz demanda, paciência, gorjeta e reputação; preço baixo enche a casa.
- **Caixa (custos):** receita, ingredientes, aluguel, contas e folha de pagamento, com lucro líquido previsto e relatório de fechamento do dia.
- **Equipe (funcionários):** contratar/demitir, salário por dia, prioridades separadas (anotar, servir, limpar, cozinhar), nível/experiência, moral e custo-benefício do dia.

## Visual

3D em Three.js com modelos codados (sem sprites), texturas aprovadas (madeira clara, linho bege, terracota, mármore branco com veios dourados, couro caramelo, azulejo verde-sálvia), luz de fim de tarde pelas janelas em arco, sombras suaves, partículas de vapor e correção de cor de filme. Interface com ícones próprios, pedidos compactos e zero emojis. Qualidade gráfica automática para rodar bem no Android.

## Estrutura do repositório

- `index.html` — o jogo completo em um único arquivo (pronto para GitHub Pages).
- `previews/` — capturas do jogo. Como o envio foi feito em texto, cada PNG também está como `*.png.b64`; rode `python3 scripts/restaurar-previews.py` para gerar os PNGs a partir dos `.b64`.
- `PARA-O-GPT.md` — contexto do projeto para colaboração com IA.
- `scripts/restaurar-previews.py` — restaura os previews a partir dos arquivos `.b64`.

## Previews

- `previews/camera-espaco-gerencia-01-salao.png` — salão maior, câmera acompanhando o Luiz.
- `previews/partida-juiz-rodada7.png` — partida com bandeja, pedidos compactos e HUD.
- `previews/mapa-maior.png` — mapa ampliado com áreas de expansão futura.
- `previews/camera-espaco-gerencia-07-precos.png` — aba de preços e margens.
- `previews/camera-espaco-gerencia-09-equipe.png` — aba de funcionários.
- `previews/camera-espaco-gerencia-11-caixa.png` — aba de caixa e custos.
