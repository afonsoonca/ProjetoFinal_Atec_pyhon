⚽ Sistema de Gestão de Torneios de Futebol

Aplicação de consola desenvolvida em Python para gerir equipas, jogadores, calendário de jogos, eventos em tempo real e tabela classificativa de um campeonato ou torneio de futebol.

📋 Funcionalidades


1. Gestão de Equipas

• Criar Equipa: Registo com validação de nomes duplicados e definição de estado (Ativa / Inativa).
• Listar e Pesquisar: Visualização de todas as equipas ou pesquisa por nome (parcial/completo) e por ID.
• Editar e Eliminar: Atualização de nome ou estado e remoção com confirmação.
• Ordenar: Ordenação manual (crescente ou decrescente) por nome, ID ou estado.

2. Gestão de Jogadores

• Criar Jogador: Associação obrigatória a uma equipa existente, atribuição de número de camisola (1 a 99) sem repetição dentro da mesma equipa e definição de estado (Ativo / Inativo).
• Listar e Pesquisar: Pesquisa por nome, ID do jogador ou filtragem de plantel por equipa.
• Editar e Ativar/Desativar: Alteração de nome, número de camisola, transferência de equipa (com verificação automática de conflitos de número) e alteração de estado.
• Ordenar: Ordenação por nome, equipa, equipa + número de camisola, estado ou ID.

3. Gestão de Jogos e Resultados

• Agendar Jogo: Seleção de equipa da casa e equipa visitante (impedindo jogos entre a mesma equipa), com validação completa de data (DD/MM/AA, incluindo anos bissextos) e hora (HH:MM).
• Gerir Eventos em Jogo: Registo de golos (com atualização automática do marcador), cartões amarelos e cartões vermelhos, associando jogador e minuto, além de opção para desfazer o último evento.
• Fechar Resultado: Encerramento oficial da partida, bloqueando novas edições e atualizando automaticamente jogos, vitórias, empates, derrotas, golos marcados/sofridos e pontos (3 por vitória, 1 por empate).
• Tabela Classificativa: Classificação ordenada automaticamente por Pontos, Diferença de Golos (DG) e Golos Marcados (GM).
• Ordenar Jogos: Ordenação por data e hora, equipa da casa, equipa de fora, estado ou ID.

4. Registo de Atividade (Logs)

• Histórico cronológico automático de todas as ações relevantes efetuadas no sistema (criação, edição, eliminação, agendamentos, eventos e fecho de resultados).

🛠️ Tecnologias e Conceitos Utilizados

• Linguagem: Python 3.10+ (utiliza estruturas match / case).
• Armazenamento em Memória: Listas e dicionários nativos sem dependência de bibliotecas externas.
• Algoritmos Implementados: Ordenação manual (Bubble/Selection Sort adaptado) sem recurso a funções de ordenação externas.

🚀 Como Executar

1. Garante que tens o Python 3.10 ou superior instalado no teu computador.
2. Clona este repositório ou descarrega o ficheiro .py:bash
git clone https://github.com/teu-utilizador/nome-do-repositorio.git
cd nome-do-repositorio
Use code with caution.
3. Executa o programa no terminal:bash
python afonsoencaGRSC0920ProjetoFinal.py
Use code with caution.

📌 Nota de Desenvolvimento

Projeto desenvolvido no âmbito escolar com foco na consolidação de lógica de programação, estruturas de dados, validações de entrada do utilizador e algoritmos de ordenação em Python.
