# Para o GPT — contexto do Restaurante do Luiz

Este repositório guarda o jogo **Restaurante do Luiz**, um jogo 3D de gerenciamento de restaurante jogável no navegador (celular e PC), criado com o Muse a pedido do Luiz. A ideia é colaborar: o Luiz e o GPT podem propor e aplicar melhorias aqui, e o Muse sincroniza/aplica no jogo jogável dele.

## O que é o jogo

- Você controla o Luiz andando pelo salão com joystick (celular) ou WASD/setas (PC), anota pedidos encostando na mesa, pega até 2 pratos no balcão de mármore e serve antes de a paciência acabar; depois limpa a mesa.
- Gerenciamento em tempo real e contínuo: clientes e equipe fluem sem parar, dias viram relatório rápido e seguem, capítulos completam na hora com decoração nova no salão.
- Escolha de culinária no início (Sushi, Padaria, Chinês, Árabe, Brasileiro, Bar, Confeitaria), cada uma com cardápio, preços, decoração própria e toque de mecânica.
- Campanha em 6 capítulos com história: Reabertura, Clientes fiéis, O crítico, Expansão (parede lateral abre virando salão novo), Equipe completa (prioridades, fila, reservas) e Assinatura da casa (pratos assinatura, eventos).
- Sistemas de gerenciamento no botão Gerenciar: preços por prato com custo/margem/preço justo e efeito real em demanda/paciência/gorjeta/reputação; caixa com receita, ingredientes, aluguel, contas, folha e lucro previsto; funcionários com contratar/demitir, salário, prioridades, nível/XP, moral e custo-benefício.
- Câmera orbital que acompanha o personagem (arrastar gira, pinça/roda zoom, botão Vista recentra), salão grande com mesas bem afastadas e três áreas de expansão futura sinalizadas.
- Progresso salvo no aparelho (localStorage) com Continuar; saves antigos são migrados sem perder progresso.

## Regras do Luiz (não quebrar)

- **Nada de low-poly** nem modelos prontos low-poly; 3D suave e detalhado, modelos codados, sem sprites/billboards como personagens.
- **Sem blur de movimento** (ele achou feio e mandou remover).
- **Zero emojis na interface**; ícones próprios (SVG), pedidos compactos e espaçamento profissional.
- Personagem **nunca pode ficar preso** nas mesas: mesas afastadas, corredores largos, colisão que desliza/contorna.
- Gráficos aprovados por ele ("gostei dos graficos"): madeira clara, linho bege, terracota, mármore branco/dourado, couro caramelo, azulejo verde-sálvia, luz quente de fim de tarde. Não regredir o visual.
- Otimizado para Android, qualidade automática; testar no tamanho de celular.
- História contínua com avanços sólidos e visíveis; sem grind vazio.
- Texto do jogo em pt-BR.

## Estrutura

- `index.html` — jogo completo em um único arquivo (Three.js embutido/clássico, sem build). É a fonte jogável; GitHub Pages serve esse arquivo.
- `previews/*.png.b64` — capturas em base64 (o envio foi em texto); `python3 scripts/restaurar-previews.py` gera os PNGs.
- `README.md` — apresentação e como jogar.

## Como colaborar

- Mudanças de código vão direto no `index.html`, mantendo o jogo em um arquivo só e jogável ao abrir.
- Teste o fluxo completo antes de entregar: menu → culinária → história → partida → anotar → cozinhar → pegar → servir → limpar → pagamento → Gerenciar → virada de dia → Continuar após recarregar.
- Declare honestamente o que foi testado de verdade e o que foi forçado por atalho de teste.
- Não coloque segredos, senhas, tokens ou dados pessoais no repositório.
