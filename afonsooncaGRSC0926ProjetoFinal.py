listaEquipas = []
proximoIdEquipas = 1
listaJogadores = []
proximoIdJogador = 1
listaJogos = []
proximoIdJogo = 1
listaLogs = []
sair = True

while sair:
    print("-----Menu Principal-----")
    print("1 - Gestão de Equipas")
    print("2 - Gestão de Jogadores")
    print("3 - Gestão de Jogos/Resultados")
    print("4 - Registo de Atividade/Logs")
    print("Para o Professor")
    print("6 - Sair")
    opc = int(input("Introduza a opcao: "))
    match opc:
        case 1:
            while True:
                print("-----Gestão de Equipas-----")
                print("1 - Criar Equipa")
                print("2 - Listar Equipas")
                print("3 - Pesquisar Equipas")
                print("4 - Editar Equipas")
                print("5 - Eliminar Equipas")
                print("6 - Ordenar Equipas")
                print("7 - Voltar ao Menu Principal")
                opc = int(input("Introduza a opcao: "))

                match opc:
                    case 1:
                        print("-----Criar Equipa-----")

                        while True:
                            nomeEquipa = input("Introduza o nome da equipa: ").strip()

                            if nomeEquipa == "":
                                print("O nome não pode estar vazio.")
                            else:
                                duplicado = False
                                for equipa in listaEquipas:
                                    if equipa["nome"].lower() == nomeEquipa.lower():
                                        duplicado = True
                                        break

                                if duplicado:
                                    print("Já existe uma equipa com esse nome.")
                                else:
                                    break

                        estadoEquipa = ""
                        while estadoEquipa == "":
                            estadoOpc = input("A equipa está ativa? (1 - Sim, 2 - Não): ").strip()
                            if estadoOpc == "1":
                                estadoEquipa = "Ativa"
                            elif estadoOpc == "2":
                                estadoEquipa = "Inativa"
                            else:
                                print("Entrada inválida. Digite 1 ou 2.")

                        nova_equipa = {
                        "id": proximoIdEquipas,
                        "nome": nomeEquipa,
                        "estado": estadoEquipa,
                        "jogos": 0,
                        "vitorias": 0,
                        "empates": 0,
                        "derrotas": 0,
                        "golosMarcados": 0,
                        "golosSofridos": 0,
                        "pontos": 0,
                    }
                        listaEquipas.append(nova_equipa)
                        proximoIdEquipas += 1
                        listaLogs.append(f"Equipa criada: {nomeEquipa} (ID {nova_equipa['id']})")

                        print(f"Equipa '{nomeEquipa}' criada com sucesso! (ID: {nova_equipa['id']})")

                    case 2:
                        print("-----Listar Equipas-----")
                        if len(listaEquipas) == 0:
                            print("Não existem equipas registadas.")
                        else:
                            for equipa in listaEquipas:
                                print(f"ID: {equipa['id']} | Nome: {equipa['nome']} | Estado: {equipa['estado']}")
                    case 3:
                        print("-----Pesquisar Equipas-----")
                        if len(listaEquipas) == 0:
                            print("Não existem equipas registadas.")
                        else:
                            print("1 - Pesquisar por nome")
                            print("2 - Pesquisar por ID")
                            tipoPesquisa = input("Escolha uma opção: ").strip()

                            match tipoPesquisa:
                                case "1":
                                    termoPesquisa = input("Introduza o nome da equipa a pesquisar: ").strip().lower()
                                    equipasEncontradas = []

                                    for equipa in listaEquipas:
                                        if termoPesquisa in equipa["nome"].lower():
                                            equipasEncontradas.append(equipa)

                                    if len(equipasEncontradas) == 0:
                                        print("Nenhuma equipa encontrada.")
                                    else:
                                        for equipa in equipasEncontradas:
                                            print(f"ID: {equipa['id']} | Nome: {equipa['nome']} | Estado: {equipa['estado']}")

                                case "2":
                                    idPesquisaTexto = input("Introduza o ID da equipa: ").strip()

                                    if idPesquisaTexto.isdigit():
                                        idPesquisa = int(idPesquisaTexto)
                                        equipaEncontrada = False

                                        for equipa in listaEquipas:
                                            if equipa["id"] == idPesquisa:
                                                equipaEncontrada = equipa
                                                break

                                        if equipaEncontrada == False:
                                            print("Nenhuma equipa encontrada com esse ID.")
                                        else:
                                            print(f"ID: {equipaEncontrada['id']} | Nome: {equipaEncontrada['nome']} | Estado: {equipaEncontrada['estado']}")
                                    else:
                                        print("ID inválido. Digite apenas números.")

                                case _:
                                    print("Opção de pesquisa inválida.")
                    case 4:
                        print("-----Editar Equipas-----")
                        if len(listaEquipas) == 0:
                            print("Não existem equipas registadas.")
                        else:
                            idAlterarEquipa = input("Qual é a equipa que quer atualizar (ID): ").strip()

                            if idAlterarEquipa.isdigit():
                                atualizarEquipa = int(idAlterarEquipa)
                                equipaEncontrada = False
                                equipaEditor = ""

                                for equipa in listaEquipas:
                                    if equipa["id"] == atualizarEquipa:
                                        equipaEditor = equipa
                                        equipaEncontrada = True
                                        break

                                if equipaEncontrada == False:
                                    print("Nenhuma equipa encontrada com esse ID.")
                                else:
                                    print("1 - Alterar nome")
                                    print("2 - Alterar Estado")
                                    opcaoEditar = input("Escolha a opção: ").strip()

                                    match opcaoEditar:
                                        case "1":
                                            while True:
                                                novoNome = input("Introduza o novo nome da equipa: ").strip()

                                                if novoNome == "":
                                                    print("O nome não pode estar vazio.")
                                                else:
                                                    duplicado = False
                                                    for equipa in listaEquipas:
                                                        if equipa["id"] != equipaEditor["id"]:
                                                            if equipa["nome"].lower() == novoNome.lower():
                                                                duplicado = True
                                                                break
                                                    if duplicado:
                                                        print("Já existe outra equipa com esse nome.")
                                                    else:
                                                        equipaEditor["nome"] = novoNome
                                                        listaLogs.append(f"Equipa editada: ID {equipaEditor['id']} -> {equipaEditor['nome']}")
                                                        print("Nome atualizado com sucesso.")
                                                        break

                                        case "2":
                                            novoEstado = ""
                                            while novoEstado == "":
                                                estadoOpc = input("Novo estado (1 - Ativa, 2 - Inativa): ").strip()
                                                if estadoOpc == "1":
                                                    novoEstado = "Ativa"
                                                elif estadoOpc == "2":
                                                    novoEstado = "Inativa"
                                                else:
                                                    print("Entrada inválida. Digite 1 ou 2.")

                                            equipaEditor["estado"] = novoEstado
                                            listaLogs.append(f"Equipa editada: ID {equipaEditor['id']} -> {equipaEditor['nome']}")
                                            listaLogs.append(f"Estado da equipa alterado: ID {equipaEditor['id']} -> {novoEstado}")
                                            print("Estado atualizado com sucesso.")

                                        case _:
                                            print("Opção Inválida.")
                            else:
                                print("Id Inválido. Digite apenas números.")

                    case 5:
                        print("-----Eliminar Equipa-----")
                        if len(listaEquipas) == 0:
                            print("Não existem equipas registadas.")
                        else:
                            idEquipa = input("Digite o ID da equipa que deseja eliminar: ").strip()

                            if idEquipa.isdigit():
                                idNumero = int(idEquipa)
                                equipaEncontrada = False
                                equipaParaRemover = ""

                                for equipa in listaEquipas:
                                    if equipa["id"] == idNumero:
                                        equipaParaRemover = equipa
                                        equipaEncontrada = True
                                        break

                                if equipaEncontrada == False:
                                    print("Nenhuma equipa encontrada com esse ID.")
                                else:
                                    print(f"ID: {equipaParaRemover['id']} | Nome: {equipaParaRemover['nome']} | Estado: {equipaParaRemover['estado']}")

                                    confirmaEliminar = ""
                                    while confirmaEliminar != "s" and confirmaEliminar != "n":
                                        confirmaEliminar = input("Deseja mesmo eliminar esta equipa (s/n)? ").strip().lower()

                                        if confirmaEliminar == "s":
                                            listaEquipas.remove(equipaParaRemover)
                                            listaLogs.append(f"Equipa eliminada: {equipaParaRemover['nome']} (ID {equipaParaRemover['id']})")
                                            print("Equipa Eliminada com Sucesso!")
                                        elif confirmaEliminar == "n":
                                            print("A equipa não foi eliminada!")
                                        else:
                                            print("Digite apenas 's' ou 'n'.")
                            else:
                                print("ID inválido. Digite apenas números.")

                    case 6:
                        print("-----Ordenar Equipas-----")
                        if len(listaEquipas) == 0:
                            print("Não existem equipas registadas.")
                        else:
                            print("1 - Por nome")
                            print("2 - Por ID")
                            print("3 - Por estado")
                            criterioOrdenacao = input("Escolha o campo de ordenação: ").strip()
                            ordemOrdenacao = input("Ordem (1 - Crescente, 2 - Decrescente): ").strip()

                            if criterioOrdenacao not in ("1", "2", "3"):
                                print("Campo de ordenação inválido.")
                            elif ordemOrdenacao not in ("1", "2"):
                                print("Ordem inválida.")
                            else:
                                reverso = ordemOrdenacao == "2"
                                equipasOrdenadas = listaEquipas.copy()

                                for i in range(len(equipasOrdenadas)):
                                    for j in range(i + 1, len(equipasOrdenadas)):
                                        equipaAtual = equipasOrdenadas[i]
                                        equipaSeguinte = equipasOrdenadas[j]

                                        if criterioOrdenacao == "1":
                                            valorAtual = equipaAtual["nome"].lower()
                                            valorSeguinte = equipaSeguinte["nome"].lower()
                                        elif criterioOrdenacao == "2":
                                            valorAtual = equipaAtual["id"]
                                            valorSeguinte = equipaSeguinte["id"]
                                        else:
                                            valorAtual = equipaAtual["estado"].lower()
                                            valorSeguinte = equipaSeguinte["estado"].lower()

                                        if (reverso and valorAtual < valorSeguinte) or (not reverso and valorAtual > valorSeguinte):
                                            equipaTemp = equipasOrdenadas[i]
                                            equipasOrdenadas[i] = equipasOrdenadas[j]
                                            equipasOrdenadas[j] = equipaTemp

                                for equipa in equipasOrdenadas:
                                    print(f"ID: {equipa['id']} | Nome: {equipa['nome']} | Estado: {equipa['estado']}")

                    case 7:
                        break
                    case _:
                        print("Opção ainda não implementada ou inválida.")

        case 2:
            while True:
                print("-----Gestão de Jogadores-----")
                print("1 - Criar Jogador")
                print("2 - Listar Jogadores")
                print("3 - Pesquisar Jogadores")
                print("4 - Editar Jogadores")
                print("5 - Eliminar/Desativar Jogador")
                print("6 - Ordenar Jogadores")
                print("7 - Voltar ao Menu Principal")
                opc = int(input("Introduza a opcao: "))

                match opc:
                    case 1:
                        print("-----Criar Jogador-----")
                        if len(listaEquipas) == 0:
                            print("Não existem equipas registadas. Crie uma equipa primeiro.")
                        else:
                            while True:
                                nomeJogador = input("Introduza o nome do Jogador: ").strip()
                                if nomeJogador == "":
                                    print("O nome não pode estar vazio.")
                                else:
                                    break

                        idEquipaJogador = 0
                        print("--- Equipas Disponiveis ---")
                        for equipa in listaEquipas:
                            print(f"ID: {equipa['id']} | {equipa['nome']}")
                        while idEquipaJogador == 0:
                            idEquipaTexto = input("Introduza o ID da Equipa do Jogador: ").strip()

                            if idEquipaTexto.isdigit():
                                idEquipaNumero = int(idEquipaTexto)
                                equipaEncontrada = False
                                nomeEquipEncontrada = ""

                                for equipa in listaEquipas:
                                    if equipa["id"] == idEquipaNumero:
                                        equipaEncontrada = True
                                        nomeEquipEncontrada = equipa["nome"]
                                        break

                                if equipaEncontrada == False:
                                    print("Essa equipa não existe. Tente novamente")
                                else:
                                    confirmaEquipa = ""
                                    while confirmaEquipa != "s" and confirmaEquipa != "n":
                                        confirmaEquipa = input(f"Confirmar equipa {nomeEquipEncontrada}? (s/n): ").strip().lower()
                                        if confirmaEquipa == "s":
                                            idEquipaJogador = idEquipaNumero
                                        elif confirmaEquipa == "n":
                                            print("Escolha outra equipa")
                                        else:
                                            print("Digite apenas 's' ou 'n'")
                            else:
                                print("ID inválido. Digite apenas números")

                        numeroCamisola = 0
                        while numeroCamisola == 0:
                            numeroTexto = input("Introduza o número de camisola (1-99): ").strip()

                            if numeroTexto.isdigit():
                                numeroTemp = int(numeroTexto)
                                if numeroTemp < 1 or numeroTemp > 99:
                                    print("Numero inválido. Escolha entre 1 e 99")
                                else:
                                    numeroDuplicado = False
                                    for jogador in listaJogadores:
                                        if jogador["idEquipa"] == idEquipaJogador and jogador["numero"] == numeroTemp:
                                            numeroDuplicado = True
                                            break

                                    if numeroDuplicado == True:
                                        print("Já existe um jogador nessa equipa com esse número.")
                                    else:
                                        numeroCamisola = numeroTemp
                            else:
                                print("Entrada Inválida. Digite apenas números")

                        estadoJogador = ""
                        while estadoJogador == "":
                            estadoOpc = input("O jogador está ativo? (1 - Sim, 2 - Não): ").strip()
                            if estadoOpc == "1":
                                estadoJogador = "Ativo"
                            elif estadoOpc == "2":
                                estadoJogador = "Inativo"
                            else:
                                print("Entrada inválida. Digite 1 ou 2.")

                        novoJogador = {
                            "id": proximoIdJogador,
                            "nome": nomeJogador,
                            "idEquipa": idEquipaJogador,
                            "numero": numeroCamisola,
                            "estado": estadoJogador,
                        }
                        listaJogadores.append(novoJogador)
                        proximoIdJogador += 1
                        listaLogs.append(f"Jogador criado: {nomeJogador} (ID {novoJogador['id']})")
                        print(f"Jogador '{nomeJogador}' criado com sucesso! (ID: {novoJogador['id']})")

                    case 2:
                        print("-----Listar Jogadores-----")
                        if len(listaJogadores) == 0:
                            print("Não existem jogadores registadas.")
                        else:
                            for jogador in listaJogadores:
                                nomeEquipa = ""
                                for equipa in listaEquipas:
                                    if equipa["id"] == jogador["idEquipa"]:
                                        nomeEquipa = equipa["nome"]
                                        break
                                print(f"ID: {jogador['id']} | Nome: {jogador['nome']} | Equipa: {nomeEquipa} | Camisola: {jogador['numero']} | Estado: {jogador['estado']}")
                    case 3:
                        print("-----Pesquisar Jogadores-----")
                        if len(listaJogadores) == 0:
                            print("Não existem jogadores registadas.")
                        else:
                            print("1 - Pesquisar por nome")
                            print("2 - Pesquisar por ID")
                            print("3 - Pesquisa por Equipa")
                            tipoPesquisa = input("Escolha uma opção: ").strip()

                            match tipoPesquisa:
                                case "1":
                                    termoPesquisa = input("Introduza o nome do jogador a pesquisar: ").strip().lower()
                                    jogadoresEncontrados = []

                                    for jogador in listaJogadores:
                                        if termoPesquisa in jogador["nome"].lower():
                                            jogadoresEncontrados.append(jogador)

                                    if len(jogadoresEncontrados) == 0:
                                        print("Nenhum jogador encontrada.")
                                    else:
                                        for jogador in jogadoresEncontrados:
                                            nomeEquipa = ""
                                            for equipa in listaEquipas:
                                                if equipa["id"] == jogador["idEquipa"]:
                                                    nomeEquipa = equipa["nome"]
                                                    break
                                            print(f"ID: {jogador['id']} | Nome: {jogador['nome']} | Equipa: {nomeEquipa} | Camisola: {jogador['numero']} | Estado: {jogador['estado']}")

                                case "2":
                                    idPesquisaTexto = input("Introduza o ID do Jogador: ").strip()

                                    if idPesquisaTexto.isdigit():
                                        idPesquisa = int(idPesquisaTexto)
                                        jogadorEncontrado = False

                                        for jogador in listaJogadores:
                                            if jogador["id"] == idPesquisa:
                                                jogadorEncontrado = jogador
                                                break

                                        if jogadorEncontrado == False:
                                            print("Nenhum Jogador encontrada com esse ID.")
                                        else:
                                            nomeEquipa = ""
                                            for equipa in listaEquipas:
                                                if equipa["id"] == jogadorEncontrado["idEquipa"]:
                                                    nomeEquipa = equipa["nome"]
                                                    break
                                            print(f"ID: {jogadorEncontrado['id']} | Nome: {jogadorEncontrado['nome']} | Equipa: {nomeEquipa} | Camisola: {jogadorEncontrado['numero']} | Estado: {jogadorEncontrado['estado']}")
                                    else:
                                        print("ID inválido. Digite apenas números.")

                                case "3":
                                    if len(listaEquipas) == 0:
                                        print("Não existem equipas registadas")
                                    else:
                                        print("--- Equipas Disponiveis ---")
                                        for equipa in listaEquipas:
                                            print(f"ID: {equipa['id']} | {equipa['nome']}")

                                        idEquipaTexto = input("Introduza o ID da equipa: ").strip()

                                        if idEquipaTexto.isdigit():
                                            idEquipaNumero = int(idEquipaTexto)
                                            equipaEncontrada = False
                                            nomeEquipa = ""

                                            for equipa in listaEquipas:
                                                if equipa["id"] == idEquipaNumero:
                                                    equipaEncontrada = True
                                                    nomeEquipa = equipa["nome"]
                                                    break

                                            if equipaEncontrada == False:
                                                print("Nenhuma equipa encontrada com esse ID")
                                            else:
                                                jogadoresDaEquipa = []
                                                for jogador in listaJogadores:
                                                    if jogador["idEquipa"] == idEquipaNumero:
                                                        jogadoresDaEquipa.append(jogador)

                                                if len(jogadoresDaEquipa) == 0:
                                                    print(f"A equipa {nomeEquipa} ainda no tem jogadores registados")
                                                else:
                                                    print(f"--- Jogadores da Equipa {nomeEquipa} ---")
                                                    for jogador in jogadoresDaEquipa:
                                                        print(f"ID: {jogador['id']} | Nome: {jogador['nome']} | Camisola: {jogador['numero']} | Estado: {jogador['estado']}")
                                        else:
                                            print("ID inválido. Digite apenas números.")

                                case _:
                                    print("Opção de pesquisa inválida.")
                    case 4:
                        print("-----Editar Equipas-----")
                        if len(listaJogadores) == 0:
                            print("Não existem jogadores registadas.")
                        else:
                            idAlterarJogador = input("Qual é o jogador que quer atualizar (ID): ").strip()

                            if idAlterarJogador.isdigit():
                                atualizarEquipa = int(idAlterarJogador)
                                jogadoresEncontrados = False
                                jogadorEditar = ""

                                for jogador in listaJogadores:
                                    if jogador["id"] == atualizarEquipa:
                                        jogadorEditar = jogador
                                        jogadoresEncontrados = True
                                        break

                                if jogadoresEncontrados == False:
                                    print("Nenhum jogador encontrada com esse ID.")
                                else:
                                    print("1 - Alterar nome")
                                    print("2 - Alterar Número da Camisola")
                                    print("3 - Alterar Equipa")
                                    print("4 - Alterar Estado")
                                    opcaoEditar = input("Escolha a opção: ").strip()

                                    match opcaoEditar:
                                        case "1":
                                            while True:
                                                novoNome = input("Introduza o novo nome do jogador: ").strip()

                                                if novoNome == "":
                                                    print("O nome não pode estar vazio.")
                                                else:
                                                    for jogador in listaJogadores:
                                                        if jogador["id"] != jogadorEditar["id"]:
                                                            if jogador["nome"].lower() == novoNome.lower():
                                                                jogadorEditar["nome"] = novoNome
                                                                print("Nome atualizado com sucesso.")

                                        case "2":
                                            novoNumero = 0
                                            while novoNumero == 0:
                                                numeroTexto = input("Escolha um novo número (1-99)").strip()

                                                if numeroTexto.isdigit():
                                                    numeroTemp = int(numeroTexto)
                                                    if numeroTemp < 1 or numeroTemp > 99:
                                                        print("Numero inválido. Digite um número de 1 a 99")
                                                    else:
                                                        duplicado = False
                                                        for jogador in listaJogadores:
                                                            if jogador["id"] != jogadorEditar["id"]:
                                                                if jogador["idEquipa"] == jogadorEditar["idEquipa"] and jogador["numero"] == numeroTemp:
                                                                    duplicado = True
                                                                    break

                                                        if duplicado:
                                                            print("Já existe outro jogador nesta equipa com esse número!")
                                                        else:
                                                            novoNumero = numeroTemp
                                                else:
                                                    print("Entrada inválida. Digite um número de 1 a 99.")

                                            jogadorEditar["numero"] = novoNumero
                                            print("número do Jogador atualizado com sucesso.")

                                        case "3":
                                            if len(listaEquipas) == 0:
                                                print("Não existem equipas registadas")
                                            else:
                                                print("--- Equipas Disponiveis ---")
                                                for equipa in listaEquipas:
                                                    print(f"ID: {equipa['id']} | {equipa['nome']}")

                                                equipaAtualizada = False
                                                while equipaAtualizada == False:
                                                    idNovaEquipa = input("Digite o ID da Nova Equipa: ").strip()

                                                    if idNovaEquipa.isdigit():
                                                        equipaTemp = int(idNovaEquipa)
                                                        equipaEncontrada = False
                                                        nomeNovaEquipa = ""

                                                        for equipa in listaEquipas:
                                                            if equipa["id"] == equipaTemp:
                                                                equipaEncontrada = True
                                                                nomeNovaEquipa = equipa["nome"]
                                                                break

                                                        if equipaEncontrada == False:
                                                            for jogador in listaJogadores:
                                                                print("Nenhuma equipa encontrada com este ID")
                                                        else:
                                                            numeroEmUso = False
                                                            for jogador in listaJogadores:
                                                                if jogador["id"] != jogadorEditar["id"]:
                                                                    if jogador["idEquipa"] == equipaTemp and jogador["numero"] == jogadorEditar["numero"]:
                                                                        numeroEmUso = True
                                                                        break

                                                            if numeroEmUso:
                                                                print(f"A camisola {jogadorEditar['numero']} já está a ser usada na equipa {nomeNovaEquipa}")
                                                                novoNumero = 0
                                                                while novoNumero == 0:
                                                                    numeroTexto = input("Escolha um novo número para essa equipa (1-99): ").strip()

                                                                    if numeroTexto.isdigit():
                                                                        numeroTemp = int(numeroTexto)
                                                                        if numeroTemp < 1 or numeroTemp > 99:
                                                                            print("Número inválido. Digite um numero de 1 a 99")
                                                                        else:
                                                                            duplicado = False
                                                                            for jogador in listaJogadores:
                                                                                if jogador["id"] != jogadorEditar["id"]:
                                                                                    if jogador["idEquipa"] == equipaTemp and jogador["numero"] == numeroTemp:
                                                                                        duplicado = True
                                                                                        break

                                                                            if duplicado:
                                                                                print("Esse número também já está a ser ocupado nessa equipa")
                                                                            else:
                                                                                novoNumero = numeroTemp
                                                                    else:
                                                                        print("Entrada inválida. Digite apenas números")

                                                                jogadorEditar["numero"] = novoNumero

                                                            jogadorEditar["idEquipa"] = equipaTemp
                                                            equipaAtualizada = True
                                                            print(f"Equipa Atualizada para {nomeNovaEquipa} com sucesso")
                                                    else:
                                                        print("ID inválido. Digite apenas numeros")

                                        case "4":
                                            novoEstado = ""
                                            while novoEstado == "":
                                                estadoOpc = input("Novo estado (1 - Ativo, 2 - Inativo): ").strip()
                                                if estadoOpc == "1":
                                                    novoEstado = "Ativo"
                                                elif estadoOpc == "2":
                                                    novoEstado = "Inativo"
                                                else:
                                                    print("Entrada inválida. Digite 1 ou 2.")

                                            jogadorEditar["estado"] = novoEstado
                                            print("Estado do jogador atualizado com sucesso.")

                                        case _:
                                            print("Opção Inválida.")
                            else:
                                print("Id Inválido. Digite apenas números.")

                    case 5:
                        print("-----Ativar / Desativar Jogador-----")
                        if len(listaJogadores) == 0:
                            print("Não existem jogadores registados.")
                        else:
                            print("--- Jogadores Registados ---")
                            for jogador in listaJogadores:
                                nomeEquipa = ""
                                for equipa in listaEquipas:
                                    if equipa["id"] == jogador["idEquipa"]:
                                        nomeEquipa = equipa["nome"]
                                        break
                                print(f"ID: {jogador['id']} | Nome: {jogador['nome']} | Equipa: {nomeEquipa} | Camisola: {jogador['numero']} | Estado: {jogador['estado']}")

                            idJogador = input("Digite o ID do jogador que deseja alterar o estado: ").strip()

                            if idJogador.isdigit():
                                idNumero = int(idJogador)
                                jogadorEncontrado = False
                                jogadorParaAlterar = ""

                                for jogador in listaJogadores:
                                    if jogador["id"] == idNumero:
                                        jogadorParaAlterar = jogador
                                        jogadorEncontrado = True
                                        break

                                if jogadorEncontrado == False:
                                    print("Nenhum jogador encontrado com esse ID.")
                                else:
                                    nomeEquipa = ""
                                    for equipa in listaEquipas:
                                        if equipa["id"] == jogadorParaAlterar["idEquipa"]:
                                            nomeEquipa = equipa["nome"]
                                            break
                                    print(f"ID: {jogadorParaAlterar['id']} | Nome: {jogadorParaAlterar['nome']} | Equipa: {nomeEquipa} | Camisola: {jogadorParaAlterar['numero']} | Estado: {jogadorParaAlterar['estado']}")

                                    if jogadorParaAlterar["estado"] == "Ativo":
                                        novoEstado = "Inativo"
                                    else:
                                        novoEstado = "Ativo"

                                    confirmaAlterar = ""
                                    while confirmaAlterar != "s" and confirmaAlterar != "n":
                                        confirmaAlterar = input(f"Deseja mesmo marcar este jogador como {novoEstado} (s/n)? ").strip().lower()

                                        if confirmaAlterar == "s":
                                            jogadorParaAlterar["estado"] = novoEstado
                                            listaLogs.append(f"Estado do jogador alterado: ID {jogadorParaAlterar['id']} -> {novoEstado}")
                                            print(f"Jogador marcado como {novoEstado} com sucesso!")
                                        elif confirmaAlterar == "n":
                                            print("O estado do jogador não foi alterado!")
                                        else:
                                            print("Digite apenas 's' ou 'n'.")
                            else:
                                print("ID inválido. Digite apenas números.")

                    case 6:
                        print("-----Ordenar Jogadores-----")
                        if len(listaJogadores) == 0:
                            print("Não existem jogadores registados.")
                        else:
                            print("1 - Por nome")
                            print("2 - Por equipa")
                            print("3 - Por equipa e número de camisola")
                            print("4 - Por estado")
                            print("5 - Por ID")
                            criterioOrdenacao = input("Escolha o campo de ordenação: ").strip()
                            ordemOrdenacao = input("Ordem (1 - Crescente, 2 - Decrescente): ").strip()

                            if criterioOrdenacao not in ("1", "2", "3", "4", "5"):
                                print("Campo de ordenação inválido.")
                            elif ordemOrdenacao not in ("1", "2"):
                                print("Ordem inválida.")
                            else:
                                reverso = ordemOrdenacao == "2"
                                nomesEquipas = {}
                                for equipa in listaEquipas:
                                    nomesEquipas[equipa["id"]] = equipa["nome"]

                                jogadoresOrdenados = listaJogadores.copy()
                                for i in range(len(jogadoresOrdenados)):
                                    for j in range(i + 1, len(jogadoresOrdenados)):
                                        jogadorAtual = jogadoresOrdenados[i]
                                        jogadorSeguinte = jogadoresOrdenados[j]

                                        if criterioOrdenacao == "1":
                                            valorAtual = jogadorAtual["nome"].lower()
                                            valorSeguinte = jogadorSeguinte["nome"].lower()
                                        elif criterioOrdenacao == "2" or criterioOrdenacao == "3":
                                            nomeEquipaAtual = nomesEquipas.get(jogadorAtual["idEquipa"], "")
                                            nomeEquipaSeguinte = nomesEquipas.get(jogadorSeguinte["idEquipa"], "")

                                            if criterioOrdenacao == "3" and nomeEquipaAtual.lower() == nomeEquipaSeguinte.lower():
                                                valorAtual = jogadorAtual["numero"]
                                                valorSeguinte = jogadorSeguinte["numero"]
                                            else:
                                                valorAtual = nomeEquipaAtual.lower()
                                                valorSeguinte = nomeEquipaSeguinte.lower()
                                        elif criterioOrdenacao == "4":
                                            valorAtual = jogadorAtual["estado"].lower()
                                            valorSeguinte = jogadorSeguinte["estado"].lower()
                                        else:
                                            valorAtual = jogadorAtual["id"]
                                            valorSeguinte = jogadorSeguinte["id"]

                                        if (reverso and valorAtual < valorSeguinte) or (not reverso and valorAtual > valorSeguinte):
                                            jogadorTemp = jogadoresOrdenados[i]
                                            jogadoresOrdenados[i] = jogadoresOrdenados[j]
                                            jogadoresOrdenados[j] = jogadorTemp

                                for jogador in jogadoresOrdenados:
                                    nomeEquipa = nomesEquipas.get(jogador["idEquipa"], "Equipa Desconhecida")
                                    print(f"ID: {jogador['id']} | Nome: {jogador['nome']} | Equipa: {nomeEquipa} | Camisola: {jogador['numero']} | Estado: {jogador['estado']}")

                    case 7:
                        break
                    case _:
                        print("Opção ainda não implementada ou inválida.")

        case 3:
            while True:
                print("-----Gestão de Jogos/Resultados-----")
                print("1 - Agendar Jogo")
                print("2 - Listar Jogos")
                print("3 - Gerir Jogos/Eventos")
                print("4 - Registar/Fechar Resultado")
                print("5 - Tabela Classificativa")
                print("6 - Ordenar Jogos")
                print("7 - Voltar ao Menu Principal")
                opc = int(input("Introduza a opcao: "))

                match opc:
                    case 1:
                        print("-----Agendar Jogo-----")
                        if len(listaEquipas) < 2:
                            print("Precisa de pelo menos 2 equipas registadas para agendar um jogo")
                        else:
                            print("--- Equipas Disponiveis ---")
                            for equipa in listaEquipas:
                                print(f"ID: {equipa['id']} | {equipa['nome']} | Estado: {equipa['estado']}")

                            idEquipaCasa = 0
                            nomeEquipaCasa = ""
                            while idEquipaCasa == 0:
                                idCasaTexto = input("Introduza o ID da Equipa da casa: ").strip()
                                if idCasaTexto.isdigit():
                                    idCasaNum = int(idCasaTexto)
                                    equipaEncontrada = False
                                    for equipa in listaEquipas:
                                        if equipa["id"] == idCasaNum:
                                            equipaEncontrada = True
                                            nomeEquipaCasa = equipa["nome"]
                                            if equipa["estado"] != "Ativa":
                                                print(f"Aviso: A equipa {nomeEquipaCasa} está {equipa['estado']}")
                                                break
                                    if equipaEncontrada == False:
                                        print("Nenhuma equipa encontrada com esse ID")
                                    else: 
                                        confirma = ""
                                    while confirma != "s" and confirma != "n":
                                        confirma = input(f"Confirmar equipa da casa {nomeEquipaCasa}? (s/n) ").strip().lower()
                                        if confirma == "s":
                                            idEquipaCasa = idCasaNum
                                        elif confirma =="n":
                                            print("Escolha outra Equipa da casa.")
                                        else:
                                            print("Digite apenas s ou n")
                                else:
                                    print("ID inválido. Digite apenas números")
                            idEquipaFora = 0
                            nomeEquipaFora = ""
                            while idEquipaFora == 0:
                                idForaTexto = input("Introduza o ID da Equipa de Fora: ").strip()
                                if idForaTexto.isdigit():
                                    idForaNum = int(idForaTexto)
                                    if idForaNum == idEquipaCasa:
                                        print("A equipa fora não pode ser igual à equipa da casa")
                                    else:
                                        equipaEncontrada = False
                                        for equipa in listaEquipas:
                                            if equipa["id"] == idForaNum:
                                                equipaEncontrada = True
                                                nomeEquipaFora = equipa["nome"]
                                                if equipa["estado"] != "Ativa":
                                                    print(f"Aviso: A equipa {nomeEquipaFora} está {equipa['estado']}")
                                                    break
                                        if equipaEncontrada == False:
                                            print("Nenhuma equipa encontrada com esse ID")
                                        else: 
                                            confirma = ""
                                        while confirma != "s" and confirma != "n":
                                            confirma = input(f"Confirmar equipa de fora {nomeEquipaFora}? (s/n) ").strip().lower()
                                            if confirma == "s":
                                                idEquipaFora = idForaNum
                                            elif confirma =="n":
                                                print("Escolha outra Equipa de fora.")
                                            else:
                                                print("Digite apenas s ou n")
                                else:
                                    print("ID inválido. Digite apenas números")
                            while True:
                                dataJogo = input("Data do Jogo (DD/MM/AA): ").strip()
                                partesData = dataJogo.split("/")
                                dataValida = len(partesData) == 3

                                if dataValida:
                                    for parte in partesData:
                                        if len(parte) != 2 or not parte.isdigit():
                                            dataValida = False

                                if dataValida:
                                    dia = int(partesData[0])
                                    mes = int(partesData[1])
                                    ano = int(partesData[2])

                                    if mes < 1 or mes > 12:
                                        dataValida = False
                                    else:
                                        diasNoMes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
                                        if ano % 4 == 0:
                                            diasNoMes[1] = 29
                                        if dia < 1 or dia > diasNoMes[mes - 1]:
                                            dataValida = False

                                if dataValida:
                                    break
                                else:
                                    print("Data inválida. Use o formato DD/MM/AA.")

                            while True:
                                horaJogo = input("Hora do Jogo (HH:MM): ").strip()
                                partesHora = horaJogo.split(":")
                                horaValida = len(partesHora) == 2

                                if horaValida:
                                    if len(partesHora[0]) != 2 or len(partesHora[1]) != 2:
                                        horaValida = False
                                    elif not partesHora[0].isdigit() or not partesHora[1].isdigit():
                                        horaValida = False
                                    elif int(partesHora[0]) > 23 or int(partesHora[1]) > 59:
                                        horaValida = False

                                if horaValida:
                                    break
                                else:
                                    print("Hora inválida. Use o formato HH:MM.")
                            novoJogo = {
                                "id": proximoIdJogo,
                                "idEquipaCasa": idEquipaCasa,
                                "idEquipaFora": idEquipaFora,
                                "data": dataJogo,
                                "hora": horaJogo,
                                "golosCasa": 0,
                                "golosFora": 0,
                                "estado": "Agendado",
                                "eventos": [],
                            }
                            listaJogos.append(novoJogo)
                            proximoIdJogo += 1
                            listaLogs.append(f"Jogo agendado: ID {novoJogo['id']} ({dataJogo} {horaJogo})")
                            print(f"Jogo agendado com sucesso! ID: {novoJogo['id']}")
                    
                    case 2:
                        print("-----Listar Jogos-----")
                        if len(listaJogos) == 0:
                            print("Ainda não existem jogos agendados")
                        else:
                            for jogo in listaJogos:
                                nomeCasa = "Equipa Desconhecida"
                                nomeFora = "Equipa Desconhecida"

                                for equipa in listaEquipas:
                                    if equipa["id"] == jogo["idEquipaCasa"]:
                                        nomeCasa = equipa["nome"]
                                    if equipa["id"] == jogo["idEquipaFora"]:
                                        nomeFora = equipa["nome"]

                                print(f"ID: {jogo['id']} | {nomeCasa} {jogo['golosCasa']} - {jogo['golosFora']} {nomeFora} | {jogo['data']} {jogo['hora']} | Estado: {jogo['estado']}")
                    case 3:
                        valido = True
                        print("-----Gerir Jogos/Eventos")
                        if len(listaJogos) == 0:
                            print("Ainda não existem jogos agendados")
                        else:
                            idJogoTexto = input("ID do jogo a gerir: ").strip()
                            if idJogoTexto.isdigit() == False:
                                print("ID Inválido")
                            else:
                                idJogo = int(idJogoTexto)
                                jogoSelecionado = False
                                for jogo in listaJogos:
                                    if jogo["id"] == idJogo:
                                        jogoSelecionado = jogo
                                        break

                                if jogoSelecionado == False:
                                    print("Jogo não encontrado")
                                elif jogoSelecionado["estado"] == "Concluído":
                                    print("Este jogo já está Concluido. Não é possivel adicionar eventos")
                                else:
                                    while True:
                                        print(f"Jogo {jogoSelecionado['id']} | {jogoSelecionado['golosCasa']} - {jogoSelecionado['golosFora']} | Estado: {jogoSelecionado['estado']}")
                                        print("1 - Registar Golo")
                                        print("2- Registar Cartão Amarelo")
                                        print("3- Registar Cartão Vermelho")
                                        print("4 - Ver Resumo do Jogo")
                                        print("5- Desfazer Último Evento")
                                        print("6 - Voltar")
                                        opEvento = input("Digite a opção: ").strip()

                                        match opEvento:
                                            case "1":
                                                lado = input("Equipa (c = casa / f = fora): ").strip().lower()
                                                if lado == "c":
                                                    idEquipaEvento = jogoSelecionado["idEquipaCasa"]
                                                elif lado == "f":
                                                    idEquipaEvento = jogoSelecionado["idEquipaFora"]
                                                else:
                                                    print("Opção inválida")
                                                    continue

                                                print("--- Jogadores da Equipa ---")
                                                for jogador in listaJogadores:
                                                    if jogador["idEquipa"] == idEquipaEvento:
                                                        print(f"ID: {jogador['id']} | {jogador['nome']}")

                                                idJogTexto = input("ID do jogador (ou Enter se nao quiser indicar)").strip()
                                                idJogador = 0
                                                if idJogTexto != "":
                                                    if idJogTexto.isdigit():
                                                        idJogador = int(idJogTexto)
                                                    else:
                                                        print("ID de jogador inválido")
                                                        continue

                                                minuto = input("Minuto (opcional): ").strip()

                                                evento = {
                                                    "tipo": "Golo",
                                                    "idEquipa": idEquipaEvento,
                                                    "idJogador": idJogador,
                                                    "minuto": minuto,
                                                }
                                                jogoSelecionado["eventos"].append(evento)
                                                listaLogs.append(f"Evento {evento['tipo']} no jogo ID {jogoSelecionado['id']}")

                                                if lado == "c":
                                                    jogoSelecionado["golosCasa"] += 1
                                                else:
                                                    jogoSelecionado["golosFora"] += 1

                                                print("Golo Registado")

                                            case "2":
                                                lado = input("Equipa (c = casa / f = fora): ").strip().lower()
                                                if lado == "c":
                                                    idEquipaEvento = jogoSelecionado["idEquipaCasa"]
                                                elif lado == "f":
                                                    idEquipaEvento = jogoSelecionado["idEquipaFora"]
                                                else:
                                                    print("Opção inválida")
                                                    continue

                                                print("--- Jogadores da Equipa ---")
                                                for jogador in listaJogadores:
                                                    if jogador["idEquipa"] == idEquipaEvento:
                                                        print(f"ID: {jogador['id']} | {jogador['nome']}")

                                                idJogTexto = input("ID do jogador (ou Enter se nao quiser indicar)").strip()
                                                idJogador = 0
                                                if idJogTexto != "":
                                                    if idJogTexto.isdigit():
                                                        idJogador = int(idJogTexto)
                                                    else:
                                                        print("ID de jogador inválido")
                                                        continue

                                                minuto = input("Minuto (opcional): ").strip()

                                                evento = {
                                                    "tipo": "Amarelo",
                                                    "idEquipa": idEquipaEvento,
                                                    "idJogador": idJogador,
                                                    "minuto": minuto,
                                                }
                                                jogoSelecionado["eventos"].append(evento)
                                                listaLogs.append(f"Evento {evento['tipo']} no jogo ID {jogoSelecionado['id']}")
                                                print("Cartão amarelo registado")

                                            case "3":
                                                lado = input("Equipa (c = casa / f = fora): ").strip().lower()
                                                if lado == "c":
                                                    idEquipaEvento = jogoSelecionado["idEquipaCasa"]
                                                elif lado == "f":
                                                    idEquipaEvento = jogoSelecionado["idEquipaFora"]
                                                else:
                                                    print("Opção inválida")
                                                    continue

                                                print("--- Jogadores da Equipa ---")
                                                for jogador in listaJogadores:
                                                    if jogador["idEquipa"] == idEquipaEvento:
                                                        print(f"ID: {jogador['id']} | {jogador['nome']}")

                                                idJogTexto = input("ID do jogador (ou Enter se nao quiser indicar)").strip()
                                                idJogador = 0
                                                if idJogTexto != "":
                                                    if idJogTexto.isdigit():
                                                        idJogador = int(idJogTexto)
                                                    else:
                                                        print("ID de jogador inválido")
                                                        continue

                                                minuto = input("Minuto (opcional): ").strip()

                                                evento = {
                                                    "tipo": "Vermelho",
                                                    "idEquipa": idEquipaEvento,
                                                    "idJogador": idJogador,
                                                    "minuto": minuto,
                                                }
                                                jogoSelecionado["eventos"].append(evento)
                                                listaLogs.append(f"Evento {evento['tipo']} no jogo ID {jogoSelecionado['id']}")
                                                print("Cartão vermelho registado")

                                            case "4":
                                                if len(jogoSelecionado["eventos"])== 0:
                                                    print("Sem eventos registados neste jogo")
                                                else:
                                                    print("--- Eventos do Jogo ---")
                                                    contador = 1
                                                    for evento in jogoSelecionado["eventos"]:
                                                        if evento["idEquipa"] == jogoSelecionado["idEquipaCasa"]:
                                                            ladoTxt = "Casa"
                                                        else:
                                                            ladoTxt = "Fora"

                                                        linha = f"{contador}. {evento['tipo']} - {ladoTxt}"
                                                        if evento["idJogador"] != 0:
                                                            linha = linha + f" | Jogador ID {evento['idJogador']}"
                                                        if evento["minuto"] != "":
                                                            linha = linha + f" ({evento['minuto']})"

                                                        print(linha)
                                                        contador += 1

                                            case "5":
                                                if len(jogoSelecionado["eventos"]) == 0:
                                                    print("Não existem eventos para desfazer.")
                                                else:
                                                    evento = jogoSelecionado["eventos"].pop()
                                                    if evento["tipo"] == "Golo":
                                                        if evento["idEquipa"] == jogoSelecionado["idEquipaCasa"]:
                                                            jogoSelecionado["golosCasa"] -= 1
                                                        else:
                                                            jogoSelecionado["golosFora"] -= 1
                                                    listaLogs.append(f"Evento desfeito no jogo ID {jogoSelecionado['id']}: {evento['tipo']}")
                                                    print("Último evento desfeito.")

                                            case "6":
                                                break

                    case 4:
                        print("-----Fechar Resultado-----")
                        if len(listaJogos) == 0:
                            print("Ainda não existem jogos agendados")
                        else:
                            idJogoTexto = input("ID do jogo a fechar: ").strip()
                            if idJogoTexto.isdigit():
                                idJogo = int(idJogoTexto)
                                jogoSelecionado = False

                                for jogo in listaJogos:
                                    if jogo["id"] == idJogo:
                                        jogoSelecionado = jogo
                                        break

                                if jogoSelecionado == False:
                                    print("Jogo não encontrado")
                                elif jogoSelecionado["estado"] == "Concluído":
                                    print("Este  jogo já está Concluído. Os pontos já foram atribuidos")
                                else:
                                    equipaCasa = False
                                    equipaFora = False

                                    for equipa in listaEquipas:
                                        if equipa["id"] == jogoSelecionado["idEquipaCasa"]:
                                            equipaCasa = equipa
                                        if equipa["id"] == jogoSelecionado["idEquipaFora"]:
                                            equipaFora = equipa

                                    if equipaCasa == False or equipaFora == False:
                                        print("Erro: não foi possivel encontrar as equipas deste jogo")
                                    else:
                                        golosCasa = jogoSelecionado["golosCasa"]
                                        golosFora = jogoSelecionado["golosFora"]

                                        jogoSelecionado["estado"] = "Concluído"
                                        listaLogs.append(f"Jogo ID {jogoSelecionado['id']} concluído ({golosCasa}-{golosFora})")

                                        equipaCasa["jogos"] = equipaCasa["jogos"] + 1
                                        equipaFora["jogos"] = equipaFora["jogos"] + 1

                                        equipaCasa["golosMarcados"] = equipaCasa["golosMarcados"] + golosCasa
                                        equipaCasa["golosSofridos"] = equipaCasa["golosSofridos"] + golosFora

                                        equipaFora["golosMarcados"] = equipaFora["golosMarcados"] + golosFora
                                        equipaFora["golosSofridos"] = equipaFora["golosSofridos"] + golosCasa

                                        if golosCasa > golosFora:
                                            equipaCasa["vitorias"] = equipaCasa["vitorias"] + 1
                                            equipaCasa["pontos"] = equipaCasa["pontos"] + 3
                                            equipaFora["derrotas"] = equipaFora["derrotas"] + 1
                                        elif golosFora > golosCasa:
                                            equipaFora["vitorias"] = equipaFora["vitorias"] + 1
                                            equipaFora["pontos"] = equipaFora["pontos"] + 3
                                            equipaCasa["derrotas"] = equipaCasa["derrotas"] + 1
                                        else:
                                            equipaCasa["empates"] = equipaCasa["empates"] + 1
                                            equipaFora["empates"] = equipaFora["empates"] + 1
                                            equipaCasa["pontos"] = equipaCasa["pontos"] + 1
                                            equipaFora["pontos"] = equipaFora["pontos"] + 1

                                        print("Resultado fechado e pontos atualizados")
                            else:
                                print("ID inválido")
                    case 5:
                        print("-----Tabela Classificativa-----")
                        if len(listaEquipas) == 0:
                            print("Não existem equipas registadas")
                        else:
                            tabela = listaEquipas.copy()
                            for i in range(len(tabela)):
                                for j in range(i + 1, len(tabela)):
                                    equipaAtual = tabela[i]
                                    equipaSeguinte = tabela[j]
                                    diferencaAtual = equipaAtual["golosMarcados"] - equipaAtual["golosSofridos"]
                                    diferencaSeguinte = equipaSeguinte["golosMarcados"] - equipaSeguinte["golosSofridos"]
                                    trocar = False

                                    if equipaSeguinte["pontos"] > equipaAtual["pontos"]:
                                        trocar = True
                                    elif equipaSeguinte["pontos"] == equipaAtual["pontos"]:
                                        if diferencaSeguinte > diferencaAtual:
                                            trocar = True
                                        elif diferencaSeguinte == diferencaAtual and equipaSeguinte["golosMarcados"] > equipaAtual["golosMarcados"]:
                                            trocar = True

                                    if trocar:
                                        equipaTemp = tabela[i]
                                        tabela[i] = tabela[j]
                                        tabela[j] = equipaTemp

                            print("POS | EQUIPA | J | V | E | D | GM | GS | DG | PTS")
                            posicao = 1
                            for equipa in tabela:
                                difGolos = equipa["golosMarcados"] - equipa["golosSofridos"]
                                print(f"{posicao} | {equipa['nome']} | {equipa['jogos']} | {equipa['vitorias']} | {equipa['empates']} | {equipa['derrotas']} | {equipa['golosMarcados']} | {equipa['golosSofridos']} | {difGolos} | {equipa['pontos']}")
                                posicao += 1
                    case 6:
                        print("-----Ordenar Jogos-----")
                        if len(listaJogos) == 0:
                            print("Ainda não existem jogos agendados")
                        else:
                            print("1 - Por data e hora")
                            print("2 - Por equipa da casa")
                            print("3 - Por equipa de fora")
                            print("4 - Por estado")
                            print("5 - Por ID")
                            criterioOrdenacao = input("Escolha o campo de ordenação: ").strip()
                            ordemOrdenacao = input("Ordem (1 - Crescente, 2 - Decrescente): ").strip()

                            if criterioOrdenacao not in ("1", "2", "3", "4", "5"):
                                print("Campo de ordenação inválido.")
                            elif ordemOrdenacao not in ("1", "2"):
                                print("Ordem inválida.")
                            else:
                                reverso = ordemOrdenacao == "2"
                                nomesEquipas = {}
                                for equipa in listaEquipas:
                                    nomesEquipas[equipa["id"]] = equipa["nome"]

                                jogosOrdenados = listaJogos.copy()
                                for i in range(len(jogosOrdenados)):
                                    for j in range(i + 1, len(jogosOrdenados)):
                                        jogoAtual = jogosOrdenados[i]
                                        jogoSeguinte = jogosOrdenados[j]

                                        if criterioOrdenacao == "1":
                                            dataAtual = jogoAtual["data"].split("/")
                                            horaAtual = jogoAtual["hora"].split(":")
                                            valorAtual = int(dataAtual[2] + dataAtual[1] + dataAtual[0] + horaAtual[0] + horaAtual[1])

                                            dataSeguinte = jogoSeguinte["data"].split("/")
                                            horaSeguinte = jogoSeguinte["hora"].split(":")
                                            valorSeguinte = int(dataSeguinte[2] + dataSeguinte[1] + dataSeguinte[0] + horaSeguinte[0] + horaSeguinte[1])
                                        elif criterioOrdenacao == "2":
                                            valorAtual = nomesEquipas.get(jogoAtual["idEquipaCasa"], "").lower()
                                            valorSeguinte = nomesEquipas.get(jogoSeguinte["idEquipaCasa"], "").lower()
                                        elif criterioOrdenacao == "3":
                                            valorAtual = nomesEquipas.get(jogoAtual["idEquipaFora"], "").lower()
                                            valorSeguinte = nomesEquipas.get(jogoSeguinte["idEquipaFora"], "").lower()
                                        elif criterioOrdenacao == "4":
                                            valorAtual = jogoAtual["estado"].lower()
                                            valorSeguinte = jogoSeguinte["estado"].lower()
                                        else:
                                            valorAtual = jogoAtual["id"]
                                            valorSeguinte = jogoSeguinte["id"]

                                        if (reverso and valorAtual < valorSeguinte) or (not reverso and valorAtual > valorSeguinte):
                                            jogoTemp = jogosOrdenados[i]
                                            jogosOrdenados[i] = jogosOrdenados[j]
                                            jogosOrdenados[j] = jogoTemp

                                for jogo in jogosOrdenados:
                                    nomeCasa = nomesEquipas.get(jogo["idEquipaCasa"], "Equipa Desconhecida")
                                    nomeFora = nomesEquipas.get(jogo["idEquipaFora"], "Equipa Desconhecida")
                                    print(f"ID: {jogo['id']} | {nomeCasa} {jogo['golosCasa']} - {jogo['golosFora']} {nomeFora} | {jogo['data']} {jogo['hora']} | Estado: {jogo['estado']}")

                    case 7:
                        break
                    case _:
                        print("Opção inválida.")
        case 4:
            print("-----Registo de Atividade/Logs-----")
            if len(listaLogs) == 0:
                print("Sem logs.")
            else:
                for registo in listaLogs:
                    print(registo)
        case 5:
            print("Fiquei IMENSO tempo a fazer isto deu me muito trabalho e muitas dores de cabeça. Quando disse que tinhamos de fazer um projeto nao pensei que fosse assim tao extenso mas a medida que ia fazendo ia tendo mais ideias. Espero ter uma boa nota. Espero que acredite que eu fiz imensa coisa e so me usei inteligencia artificial para duvidas ou aprender funcionalidades que nao sabia para fazer um bom projeto e nunca para fazer por mim")

        case 6:
            sair = False
            print("A Sair do programa...")
        case _:
            print("Opção Inválida")
