# -> Funções auxiliares para o sistema de biblioteca <-

# Função para exibir o menu principal e solicitar a opção do usuário.
def exibir_menu():
    print("\n------ MENU PRINCIPAL ------")
    print("[1] Cadastrar livro")
    print("[2] Cadastrar usuário")
    print("[3] Listar livros")
    print("[4] Listar usuários")
    print("[5] Realizar empréstimos")
    print("[6] Realizar devolução")
    print("[7] Consultar situação de um livro")
    print("[8] Consultar resumo da biblioteca")
    print("[9] Alterar dados de um livro")
    print("[10] Alterar dados de um usuário")
    print("[11] Excluir livro")
    print("[12] Excluir usuário")
    print("[13] Visualizar matriz de movimentação")
    print("[14] Consultar análise estatística")
    print("[15] Consultar ranking de livros")
    print("[16] Realizar busca recursiva")
    print("[17] Consultar soma recursiva de empréstimos")
    print("[18] Gerar relatório consolidado")
    print("[0] Encerrar aplicação")
    print("[0] Sair")

    # Solicita a opção do usuário e valida a entrada.
    while True:
        try:
            # Obriga o usuário a digitar um número inteiro de 0 a 12.
            return int(input(" -> Informe a opção desejada: "))
        except ValueError:
            print("⚠ Digite um número inteiro de 0 a 12.")

# Função para cadastrar livros no sistema.
def cadastrar_livros(livros):
    codigo = input("|Código do livro: ").strip()

    # Valida se o código do livro já está cadastrado.
    while codigo in livros:
        print("⚠ Esse código já está cadastrado. Digite outro.")

        codigo = input("|Código do livro: ").strip()
        # strip() remove espaços em branco no início e no final da string.

    titulo = input("|Título da obra: ").strip()

    while not titulo:
        print("⚠ O título é obrigatório.")

        titulo = input("|Título da obra: ").strip()

    autor = input("|Nome do autor: ").strip()

    while not autor:
        print("⚠ O nome do autor é obrigatório.")

        autor = input("|Nome do autor: ").strip()

    categoria = input("|Categoria da obra: ").strip()

    while not categoria:
        print("⚠ A categoria é obrigatória.")
        categoria = input("|Categoria da obra: ").strip()

    while True:
        try:
            # Solicita a quantidade de exemplares do livro e valida a entrada.
            quantidade = int(input("|Quantidade total de exemplares: "))
        except ValueError:
            # Solicita novamente a entrada caso não seja um número inteiro.
            print("⚠ Digite um número inteiro.")
            continue
        # Valida se a quantidade de exemplares é maior que zero.
        if quantidade <= 0:
            # Solicita novamente a entrada caso a quantidade seja menor ou igual a zero / Obriga o usuário a digitar uma quantidade maior que zero.
            print("⚠ A quantidade de exemplares deve ser maior que zero.")
            continue
        break

    # Retorna um dicionário com as informações do livro cadastrado.
    return {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "categoria": categoria,
        "quantidade": quantidade,
        "disponiveis": quantidade,
    }


def alterar_livro(livros):
    """Altera os dados de um livro cadastrado pelo seu código."""
    codigo = input("|Código do livro que deseja alterar: ").strip()
    livro = buscar_livros(livros, codigo)

    if livro is None:
        print("⚠ Livro não encontrado.")
        return

    print(f"Alterando: {livro['titulo']} ({codigo})")
    print("Pressione Enter para manter o valor atual de um campo.")

    titulo = input(f"|Título [{livro['titulo']}]: ").strip()
    autor = input(f"|Autor [{livro['autor']}]: ").strip()
    categoria = input(f"|Categoria [{livro['categoria']}]: ").strip()

    emprestados = livro["quantidade"] - livro["disponiveis"]
    quantidade = livro["quantidade"]

    while True:
        entrada = input(f"|Total de exemplares [{quantidade}]: ").strip()

        if entrada == "":
            break

        try:
            nova_quantidade = int(entrada)
        except ValueError:
            print("⚠ Digite um número inteiro.")
            continue

        if nova_quantidade <= 0:
            print("⚠ A quantidade deve ser maior que zero.")
        elif nova_quantidade < emprestados:
            print(f"⚠ Já há {emprestados} exemplar(es) emprestado(s).")
        else:
            quantidade = nova_quantidade
            break

    livro["titulo"] = titulo or livro["titulo"]
    livro["autor"] = autor or livro["autor"]
    livro["categoria"] = categoria or livro["categoria"]
    livro["quantidade"] = quantidade
    livro["disponiveis"] = quantidade - emprestados

    print("✔ Livro alterado com sucesso.")

def excluir_livro(livros, emprestimos):
    """Exclui um livro sem empréstimos ativos após confirmação."""
    codigo = input("|Código do livro que deseja excluir: ").strip()
    livro = buscar_livros(livros, codigo)

    if livro is None:
        print("⚠ Livro não encontrado.")
        return

    for emprestimo in emprestimos:
        if emprestimo["codigo_livro"] == codigo:
            print("⚠ Este livro possui empréstimo ativo e não pode ser excluído.")
            return

    confirmacao = input(f"Excluir '{livro['titulo']}'? [s/n]: ").strip().lower()

    if confirmacao == "s":
        del livros[codigo]
        print("✔ Livro excluído com sucesso.")
    else:
        print("Exclusão cancelada.")

# Função para cadastrar usuários no sistema.
def cadastrar_usuarios(usuarios):
    codigo = input("|Código do usuário: ").strip()
    # Valida se o código do usuário já está cadastrado.
    while codigo in usuarios:
        # Solicita novamente o código do usuário caso já exista / Obriga o usuário a digitar um código único para o usuário.
        print("⚠ Este código já existe.")
        codigo = input("|Informe outro código: ").strip()

    # Solicita o nome completo do usuário e valida a entrada.
    nome = input("|Nome completo: ").strip()
    while not nome:
        # Solicita novamente o nome completo do usuário caso não tenha sido informado / Obriga o usuário a digitar um nome completo.
        print("⚠ O nome é obrigatório.")
        nome = input("|Nome completo: ").strip()
    # Solicita o tipo de usuário e valida a entrada.
    pergunta = "|Tipo de usuário [1] Estudante [2] Professor [3] Funcionário: "
    tipo = input(pergunta).strip()
    # Valida se o tipo de usuário é válido (1, 2 ou 3).
    # strip() remove espaços em branco no início e no final da string.

    while tipo not in ("1", "2", "3"):
        print("⚠ Opção inválida. Digite 1, 2 ou 3.")
        tipo = input(pergunta).strip()

    curso = input("|Curso ou setor ao qual está vinculado: ").strip()
    while not curso:
        print("⚠ O curso ou setor é obrigatório.")
        curso = input("|Curso ou setor ao qual está vinculado: ").strip()

    return {
        "codigo": codigo,
        "Nome Completo": nome,
        "Tipo de usuário": tipo,
        "Curso": curso,
        "Emprestimos_realizados": 0,
    }

def alterar_usuario(usuarios):
    """Atualiza os dados de um usuário cadastrado pelo seu código."""
    codigo = input("|Código do usuário que deseja alterar: ").strip()
    usuario = buscar_usuarios(usuarios, codigo)

    if usuario is None:
        print("⚠ Usuário não encontrado.")
        return

    print("Pressione Enter para manter o valor atual de um campo.")

    nome = input(f"|Nome completo [{usuario['Nome Completo']}]: ").strip()

    print(f"|Tipo atual: {usuario['Tipo de usuário']}")
    pergunta = "|Novo tipo [1] Estudante [2] Professor [3] Funcionário: "
    tipo = input(pergunta).strip()

    while tipo not in ("", "1", "2", "3"):
        print("⚠ Digite 1, 2 ou 3, ou pressione Enter para manter o tipo.")
        tipo = input(pergunta).strip()

    curso = input(f"|Curso ou setor [{usuario['Curso']}]: ").strip()

    usuario["Nome Completo"] = nome or usuario["Nome Completo"]
    usuario["Tipo de usuário"] = tipo or usuario["Tipo de usuário"]
    usuario["Curso"] = curso or usuario["Curso"]

    print("✔ Usuário alterado com sucesso.")

def excluir_usuario(usuarios, emprestimos):
    """Exclui um usuário sem empréstimos ativos após confirmação."""
    codigo = input("|Código do usuário que deseja excluir: ").strip()
    usuario = buscar_usuarios(usuarios, codigo)

    if usuario is None:
        print("⚠ Usuário não encontrado.")
        return

    for emprestimo in emprestimos:
        if emprestimo["codigo_usuario"] == codigo:
            print("⚠ Este usuário possui empréstimo ativo e não pode ser excluído.")
            return

    nome = usuario["Nome Completo"]
    confirmacao = input(f"Excluir o cadastro de {nome}? [s/n]: ").strip().lower()

    if confirmacao == "s":
        del usuarios[codigo]
        print("✔ Usuário excluído com sucesso.")
    else:
        print("Exclusão cancelada.")

# Função para buscar livros no sistema.
def buscar_livros(livros, codigo):
    # Retorna o livro correspondente ao código informado, ou None se não encontrado.
    return livros.get(codigo, None)


# Função para buscar usuários no sistema.
def buscar_usuarios(usuarios, codigo):
    # Retorna o usuário correspondente ao código informado, ou None se não encontrado.
    return usuarios.get(codigo, None)

# Função para realizar empréstimos de livros.
def realizar_emprestimo(livros, usuarios, emprestimos):
    # Valida se há usuários e livros cadastrados antes de realizar o empréstimo.
    # if not usuarios or not livros: (objetivo: verificar se há usuários e livros cadastrados antes de realizar o empréstimo)
    if not usuarios or not livros:
        print(
            "⚠ Cadastre pelo menos um usuário e um livro antes de fazer um empréstimo."
        )
        return

    # Solicita o código do usuário e busca o usuário correspondente.
    codigo_usuario = input("|Código do usuário: ").strip()
    # Valida se o usuário existe no sistema.
    usuario = buscar_usuarios(usuarios, codigo_usuario)
    while not usuario:
        print("⚠ Usuário não encontrado.")
        # Solicita novamente o código do usuário caso não exista / Obriga o usuário a digitar um código válido para o usuário.
        codigo_usuario = input("|Código do usuário: ").strip()
        # Chamada da função buscar_usuarios para verificar se o usuário existe no sistema.
        usuario = buscar_usuarios(usuarios, codigo_usuario)

    # Solicita o código do livro e busca o livro correspondente.
    codigo_livro = input("|Código do livro: ").strip()
    # Valida se o livro existe no sistema.
    # Chama a função buscar_livros para verificar se o livro existe no sistema.
    livro = buscar_livros(livros, codigo_livro)

    if livros is None:
        # Valida se o livro existe no sistema.
        print("⚠ Livro não encontrado no sistema.")
        return
    # Valida se o livro está disponível para empréstimo.
    while not livro:
        print("⚠ Livro não encontrado.")
        # Solicita novamente o código do livro caso não exista / Obriga o usuário a digitar um código válido para o livro.
        codigo_livro = input("|Código do livro: ").strip()
        livro = buscar_livros(livros, codigo_livro)
    # Valida se há exemplares disponíveis para empréstimo.
    if livro["disponiveis"] <= 0:
        # Valida se há exemplares disponíveis para empréstimo.
        print("⚠ Não há exemplares disponíveis para empréstimo.")
        return

    while True:
        try:
            # Solicita a quantidade de dias para o empréstimo e valida a entrada.
            dias_emprestimo = int(
                input("|Informe a quantidade de dias para o empréstimo: ")
            )
        # Valida se a quantidade de dias é um número inteiro maior que zero.
        except ValueError:
            # Solicita novamente a entrada caso não seja um número inteiro.
            print("⚠ Digite um número inteiro.")
            continue
        # Valida se a quantidade de dias é maior que zero.
        if dias_emprestimo <= 0:
            # Solicita novamente a entrada caso a quantidade seja menor ou igual a zero / Obriga o usuário a digitar uma quantidade maior que zero.
            print("⚠ A quantidade de dias deve ser maior que zero.")
            continue
        break

    # Cria um dicionário com as informações do empréstimo e adiciona à lista de empréstimos.
    emprestimo = {
        "codigo_usuario": codigo_usuario,
        "codigo_livro": codigo_livro,
        "dias_emprestimo": dias_emprestimo,
    }

    # Adiciona o empréstimo à lista de empréstimos, atualiza a quantidade de exemplares disponíveis e incrementa o contador de empréstimos realizados pelo usuário.

    emprestimos.append(emprestimo)
    # Atualiza a quantidade de exemplares disponíveis do livro.
    livro["disponiveis"] -= 1

    # Incrementa o contador de empréstimos realizados pelo usuário.
    usuarios[codigo_usuario]["Emprestimos_realizados"] += 1

    # Obtém o nome completo do usuário para exibir na mensagem de sucesso.
    nome_usuario = usuarios[codigo_usuario]["Nome Completo"]

    # Exibe uma mensagem de sucesso informando que o empréstimo foi realizado com sucesso.
    print(
        f"[Empréstimo realizado com sucesso ✔] "
        f"-> '{livro['titulo']}' foi emprestado para {nome_usuario} "
        f"por {dias_emprestimo} dias."
    )

# Função para realizar devoluções de livros.
def realizar_devolucao(livros, usuarios, emprestimos, devolucoes):

    # Valida se há empréstimos registrados antes de realizar a devolução.
    if not emprestimos:
        print("⚠ Não há empréstimos registrados.")
        return

    # Solicita o código do usuário e busca o usuário correspondente.
    codigo_usuario = input("|Código do usuário: ").strip()
    # Valida se o usuário existe no sistema.
    usuario = buscar_usuarios(usuarios, codigo_usuario)
    while not usuario:
        print("⚠ Usuário não encontrado.")

        # Solicita novamente o código do usuário caso não exista / Obriga o usuário a digitar um código válido para o usuário.
        codigo_usuario = input("|Código do usuário: ").strip()
        usuario = buscar_usuarios(usuarios, codigo_usuario)

    # Solicita o código do livro e busca o livro correspondente.
    codigo_livro = input("|Código do livro: ").strip()
    livro = buscar_livros(livros, codigo_livro)
    while not livro:
        print("⚠ Livro não encontrado.")
        # Solicita novamente o código do livro caso não exista / Obriga o usuário a digitar um código válido para o livro.
        codigo_livro = input("|Código do livro: ").strip()
        livro = buscar_livros(livros, codigo_livro)

    # Procura o empréstimo correspondente ao usuário e livro informados.
    emprestimo_encontrado = None
    for emprestimo in emprestimos:
        if (
            # Verifica se o código do usuário e do livro correspondem ao empréstimo atual.
            emprestimo["codigo_usuario"] == codigo_usuario
            and emprestimo["codigo_livro"] == codigo_livro
        ):
            # Se encontrado, armazena o empréstimo na variável emprestimo_encontrado e sai do loop.
            emprestimo_encontrado = emprestimo
            break

    # Valida se o empréstimo foi encontrado para o usuário e livro informados.
    if not emprestimo_encontrado:
        print("⚠ Empréstimo não encontrado para este usuário e livro.")
        return

    # Remove o empréstimo da lista de empréstimos, atualiza a quantidade de exemplares disponíveis do livro, adiciona o empréstimo à lista de devoluções e decrementa o contador de empréstimos realizados pelo usuário.
    emprestimos.remove(emprestimo_encontrado)

    # Atualiza a quantidade de exemplares disponíveis do livro.
    livros[codigo_livro]["disponiveis"] += 1

    # Adiciona o empréstimo à lista de devoluções.
    devolucoes.append(emprestimo_encontrado)

    # Decrementa o contador de empréstimos realizados pelo usuário.
    usuarios[codigo_usuario]["Emprestimos_realizados"] -= 1

    # Obtém o nome completo do usuário e o título do livro para exibir na mensagem de sucesso.
    nome_usuario = usuarios[codigo_usuario]["Nome Completo"]

    # Obtém o título do livro para exibir na mensagem de sucesso.
    titulo_livro = livros[codigo_livro]["titulo"]

    # Exibe uma mensagem de sucesso informando que a devolução foi realizada com sucesso.
    print(
        f"[Devolução realizada com sucesso ✔] "
        f"-> '{titulo_livro}' foi devolvido por {nome_usuario}."
    )

# Função para consultar a situação de um livro.
def consultar_livros(livros):

    # Valida se há livros cadastrados antes de realizar a consulta.
    if not livros:
        print("⚠ Nenhum livro cadastrado.")
        return

    # Solicita o código do livro e valida a entrada.
    codigo_livro = input("|Código do livro: ").strip()

    # Valida se o livro existe no sistema.
    while codigo_livro not in livros:
        print("⚠ Livro não encontrado no sistema.")
        # Solicita novamente o código do livro caso não exista / Obriga o usuário a digitar um código válido para o livro.
        codigo_livro = input("|Código do livro: ").strip()

    # Obtém as informações do livro correspondente ao código informado. (codigo_livro) e calcula a quantidade de exemplares emprestados.
    livro = livros[codigo_livro]
    total = livro["quantidade"]
    disponiveis = livro["disponiveis"]
    emprestados = total - disponiveis

    # Exibe as informações do livro, incluindo código, título, autor, categoria, total de exemplares, exemplares disponíveis e exemplares emprestados.
    print("------ SITUAÇÃO DO LIVRO ------")
    print(f"Código: {codigo_livro}")
    print(f"Título: {livro['titulo']}")
    print(f"Autor: {livro['autor']}")
    print(f"Categoria: {livro['categoria']}")
    print(f"Total de exemplares: {total}")
    print(f"Exemplares disponíveis: {disponiveis}")
    print(f"Exemplares emprestados: {emprestados}")

# Função para consultar o resumo da biblioteca.
def resumo_biblioteca(livros, usuarios, emprestimos):
    # Calcula o total de livros, usuários, empréstimos ativos, exemplares disponíveis e exemplares emprestados.
    # sum(livro["disponiveis"] for livro in livros.values()) e livro["quantidade"] for livro in livros.values()) - Essas expressões utilizam a função sum() para calcular a soma dos valores de exemplares disponíveis e exemplares totais de todos os livros cadastrados na biblioteca.

    total_livros = len(livros)
    total_usuarios = len(usuarios)
    emprestimos_ativos = len(emprestimos)
    total_disponiveis = sum(livro["disponiveis"] for livro in livros.values())
    total_exemplares = sum(livro["quantidade"] for livro in livros.values())
    total_emprestimos = total_exemplares - total_disponiveis

    # Exibe o resumo da biblioteca, incluindo o total de livros cadastrados, usuários cadastrados, empréstimos ativos, exemplares disponíveis e exemplares emprestados.
    print("------ RESUMO DA BIBLIOTECA ------")
    print(f"|Livros cadastrados: {total_livros}")
    print(f"|Usuários cadastrados: {total_usuarios}")
    print(f"|Empréstimos ativos: {emprestimos_ativos}")
    print(f"|Exemplares disponíveis: {total_disponiveis}")
    print(f"|Exemplares emprestados: {total_emprestimos}")

def somar_emprestimos_recursivo(quantidades, indice=0):
    # Caso-base: todos os valores já foram percorridos.
    if indice == len(quantidades):
        return 0

    # Chamada recursiva: soma os valores a partir da próxima posição.
    soma_restante = somar_emprestimos_recursivo(quantidades, indice + 1)

    # Retorno acumulado: soma o valor atual ao restante.
    return quantidades[indice] + soma_restante

def analisar_estatisticas(livros, usuarios, emprestimos, devolucoes):
    por_livro = dict.fromkeys(livros, 0)
    por_usuario = dict.fromkeys(usuarios, 0)

    for registro in emprestimos + devolucoes:
        codigo_livro = registro["codigo_livro"]
        codigo_usuario = registro["codigo_usuario"]

        if codigo_livro in por_livro:
            por_livro[codigo_livro] += 1

        if codigo_usuario in por_usuario:
            por_usuario[codigo_usuario] += 1

    total_emprestimos = len(emprestimos) + len(devolucoes)
    total_por_usuario = somar_emprestimos_recursivo(list(por_usuario.values()))
    total_por_livro = somar_emprestimos_recursivo(list(por_livro.values()))

    media_usuario = total_por_usuario / len(usuarios) if usuarios else 0
    media_livro = total_por_livro / len(livros) if livros else 0

    total_exemplares = sum(livro["quantidade"] for livro in livros.values())
    disponiveis = sum(livro["disponiveis"] for livro in livros.values())
    emprestados = total_exemplares - disponiveis

    percentual_disponiveis = disponiveis / total_exemplares * 100 if total_exemplares else 0
    percentual_emprestados = emprestados / total_exemplares * 100 if total_exemplares else 0

    print("\n------ ANÁLISE ESTATÍSTICA ------")
    print(f"|Total de empréstimos realizados: {total_emprestimos}")
    print(f"|Média de empréstimos por usuário: {media_usuario:.2f}")
    print(f"|Média de empréstimos por livro: {media_livro:.2f}")

    livros_emprestados = {
        codigo: total for codigo, total in por_livro.items() if total > 0
    }

    if livros_emprestados:
        mais = max(livros_emprestados, key=livros_emprestados.get)
        menos = min(livros_emprestados, key=livros_emprestados.get)
        print(f"|Livro mais emprestado: {livros[mais]['titulo']} ({por_livro[mais]})")
        print(f"|Livro menos emprestado: {livros[menos]['titulo']} ({por_livro[menos]})")
    else:
        print("|Nenhum livro cadastrado com empréstimos registrados.")

    usuario_mais = max(por_usuario, key=por_usuario.get, default=None)
    if usuario_mais is not None and por_usuario[usuario_mais] > 0:
        nome = usuarios[usuario_mais]["Nome Completo"]
        print(f"|Usuário que mais realizou empréstimos: {nome} ({por_usuario[usuario_mais]})")
    else:
        print("|Nenhum usuário cadastrado com empréstimos registrados.")

    print(f"|Percentual de exemplares disponíveis: {percentual_disponiveis:.2f}%")
    print(f"|Percentual de exemplares emprestados: {percentual_emprestados:.2f}%")

def visualizar_matriz(livros, usuarios, emprestimos, devolucoes):
    """Exibe os empréstimos por usuário e livro, com totais por linha e coluna."""
    if not usuarios or not livros:
        print("⚠ Cadastre pelo menos um usuário e um livro para visualizar a matriz.")
        return

    codigos_usuarios = list(usuarios)
    codigos_livros = list(livros)

    matriz = []
    for codigo_usuario in codigos_usuarios:
        matriz.append([0] * len(codigos_livros))

    for registro in emprestimos + devolucoes:
        codigo_usuario = registro["codigo_usuario"]
        codigo_livro = registro["codigo_livro"]

        if codigo_usuario in usuarios and codigo_livro in livros:
            linha = codigos_usuarios.index(codigo_usuario)
            coluna = codigos_livros.index(codigo_livro)
            matriz[linha][coluna] += 1

    print("------ MATRIZ DE MOVIMENTAÇÃO ------")
    print(" | ".join(["Usuário"] + codigos_livros + ["Total"]))

    totais_colunas = [0] * len(codigos_livros)

    for indice, linha in enumerate(matriz):
        valores = [codigos_usuarios[indice]]

        for coluna, quantidade in enumerate(linha):
            valores.append(str(quantidade))
            totais_colunas[coluna] += quantidade

        valores.append(str(sum(linha)))
        print(" | ".join(valores))

    rodape = ["Total"]
    for total in totais_colunas:
        rodape.append(str(total))

    rodape.append(str(sum(totais_colunas)))
    print(" | ".join(rodape))

def exibir_ranking_livros(livros, emprestimos, devolucoes):
    totais = dict.fromkeys(livros, 0)

    for registro in emprestimos + devolucoes:
        codigo = registro["codigo_livro"]
        if codigo in totais:
            totais[codigo] += 1

    ranking = sorted(
        (codigo for codigo in totais if totais[codigo] > 0),
        key=lambda codigo: (
            -totais[codigo],
            livros[codigo]["titulo"].casefold(),
        ),
    )

    print("\n------ RANKING DE LIVROS MAIS EMPRESTADOS ------")

    if not ranking:
        print("Nenhum livro cadastrado possui empréstimos registrados.")
        return

    print("Posição | Código | Título | Autor | Empréstimos realizados")

    def mostrar_posicao(indice):
        if indice == len(ranking):
            return

        codigo = ranking[indice]
        livro = livros[codigo]

        print(
            f"{indice + 1}º | {codigo} | {livro['titulo']} | "
            f"{livro['autor']} | {totais[codigo]}"
        )

        mostrar_posicao(indice + 1)

    mostrar_posicao(0)

def exibir_relatorio_final(livros, usuarios, emprestimos, devolucoes):
    por_livro = dict.fromkeys(livros, 0)
    por_usuario = dict.fromkeys(usuarios, 0)

    # O histórico inclui os empréstimos ativos e os já devolvidos.
    for registro in emprestimos + devolucoes:
        codigo_livro = registro["codigo_livro"]
        codigo_usuario = registro["codigo_usuario"]

        if codigo_livro in por_livro:
            por_livro[codigo_livro] += 1

        if codigo_usuario in por_usuario:
            por_usuario[codigo_usuario] += 1

    livros_por_categoria = {}
    total_exemplares = 0
    exemplares_emprestados = 0

    for livro in livros.values():
        categoria = livro["categoria"]
        livros_por_categoria[categoria] = livros_por_categoria.get(categoria, 0) + 1

        total_exemplares += livro["quantidade"]
        exemplares_emprestados += livro["quantidade"] - livro["disponiveis"]

    percentual_utilizacao = 0
    if total_exemplares:
        percentual_utilizacao = exemplares_emprestados / total_exemplares * 100

    livro_mais = min(
        por_livro,
        key=lambda codigo: (-por_livro[codigo], livros[codigo]["titulo"].casefold()),
        default=None,
    )
    usuario_mais = min(
        por_usuario,
        key=lambda codigo: (
            -por_usuario[codigo],
            usuarios[codigo]["Nome Completo"].casefold(),
        ),
        default=None,
    )

    print("\n------ RELATÓRIO CONSOLIDADO FINAL ------")
    print(f"|Total de livros cadastrados: {len(livros)}")
    print(f"|Total de usuários cadastrados: {len(usuarios)}")
    print(f"|Total de empréstimos realizados: {len(emprestimos) + len(devolucoes)}")
    print(f"|Total de empréstimos ativos: {len(emprestimos)}")
    print(f"|Total de devoluções realizadas: {len(devolucoes)}")

    if livro_mais is not None and por_livro[livro_mais] > 0:
        titulo = livros[livro_mais]["titulo"]
        print(f"|Livro mais emprestado: {titulo} ({por_livro[livro_mais]})")
    else:
        print("|Livro mais emprestado: nenhum livro cadastrado com empréstimos.")

    if usuario_mais is not None and por_usuario[usuario_mais] > 0:
        nome = usuarios[usuario_mais]["Nome Completo"]
        print(f"|Usuário que mais utilizou a biblioteca: {nome} ({por_usuario[usuario_mais]})")
    else:
        print("|Usuário que mais utilizou a biblioteca: nenhum usuário cadastrado com empréstimos.")

    if livros_por_categoria:
        categoria_mais = min(
            livros_por_categoria,
            key=lambda categoria: (-livros_por_categoria[categoria], categoria.casefold()),
        )
        quantidade = livros_por_categoria[categoria_mais]
        print(f"|Categoria com mais livros: {categoria_mais} ({quantidade})")
        print("|Quantidade de livros por categoria:")

        for categoria in sorted(livros_por_categoria, key=str.casefold):
            print(f"  - {categoria}: {livros_por_categoria[categoria]}")
    else:
        print("|Categoria com mais livros: nenhuma categoria cadastrada.")
        print("|Quantidade de livros por categoria: nenhuma categoria cadastrada.")

    print(f"|Percentual de utilização do acervo: {percentual_utilizacao:.2f}%")

def buscar_cadastro_recursivo(cadastros, codigo, indice=0):
    if indice == len(cadastros):
        return None

    cadastro = cadastros[indice]

    if cadastro["codigo"] == codigo:
        return cadastro

    return buscar_cadastro_recursivo(cadastros, codigo, indice + 1)

def consultar_busca_recursiva(livros, usuarios):
    tipo = input("|Buscar [1] Livro ou [2] Usuário: ").strip()

    if tipo == "1":
        cadastros = livros
        campo = "titulo"
    elif tipo == "2":
        cadastros = usuarios
        campo = "Nome Completo"
    else:
        print("⚠ Opção inválida. Digite 1 ou 2.")
        return

    codigo = input("|Código do cadastro: ").strip()
    resultado = buscar_cadastro_recursivo(list(cadastros.values()), codigo)

    if resultado is None:
        print("⚠ Cadastro não encontrado.")
    else:
        print(f"✔ Encontrado: {resultado['codigo']} | {resultado[campo]}")  
# Programa principal
# Dicionários para armazenar livros e usuários, e listas para armazenar empréstimos e devoluções.

livros = {}
usuarios = {}
emprestimos = []
devolucoes = []

print("---- SEJA BEM-VINDA À BIBLIOPY ----")

# Loop principal do programa, que exibe o menu e executa as opções escolhidas pelo usuário.
while True:
    # Exibe o menu principal e solicita a opção do usuário.
    num = exibir_menu()

    # Executa a ação correspondente à opção escolhida pelo usuário, utilizando a estrutura match-case.
    match num:
        # Cada case corresponde a uma opção do menu, e as funções auxiliares são chamadas para realizar as operações desejadas.
        # Case 1: Cadastrar livro, Case 2: Cadastrar usuário, Case 3: Listar livros, Case 4: Listar usuários, Case 5: Realizar empréstimos, Case 6: Realizar devolução, Case 7: Consultar situação de um livro, Case 8: Consultar resumo da biblioteca, Case 0: Sair do programa.

        case 1:
            # Solicita o cadastro de um livro e adiciona ao dicionário de livros.
            livro = cadastrar_livros(livros)
            livros[livro["codigo"]] = livro
            print("[Livro cadastrado com sucesso ✔]")

        case 2:
            # Solicita o cadastro de um usuário e adiciona ao dicionário de usuários.
            usuario = cadastrar_usuarios(usuarios)
            usuarios[usuario["codigo"]] = usuario
            print("[Usuário cadastrado com sucesso ✔]")

        case 3:
            # Lista os livros cadastrados no sistema, exibindo suas informações de forma organizada.
            if not livros:
                # Valida se há livros cadastrados antes de listar. / Se não houver livros cadastrados, exibe uma mensagem informando que não há livros cadastrados.
                print("Nenhum livro cadastrado.")
            else:
                print("------ LIVROS CADASTRADOS ------")
                # Define o cabeçalho da tabela de livros cadastrados, contendo os títulos das colunas.
                cabecalho = (
                    "Código",
                    "Título",
                    "Autor",
                    "Categoria",
                    "Total",
                    "Disponíveis",
                )
                linhas = [cabecalho]
                # Adiciona as informações de cada livro ao final da lista de linhas, formatando os valores para exibição.
                for livro in livros.values():
                    linhas.append(
                        (
                            livro["codigo"],
                            livro["titulo"],
                            livro["autor"],
                            livro["categoria"],
                            str(livro["quantidade"]),
                            str(livro["disponiveis"]),
                        )
                    )
                # Calcula a largura máxima de cada coluna, considerando o tamanho dos valores em cada linha.
                larguras = [
                    max(len(valor) for valor in coluna) for coluna in zip(*linhas)
                ]

                # Exibe as informações dos livros cadastrados em formato de tabela, alinhando os valores de acordo com a largura máxima de cada coluna.
                # Essa estrutura de repetição percorre cada linha da lista de linhas, e para cada linha, percorre cada valor e o alinha à esquerda ou à direita, dependendo do índice da coluna. Em seguida, os valores são unidos com " | " e exibidos na tela.

                for linha in linhas:
                    celulas = []
                    for indice, valor in enumerate(linha):
                        largura = larguras[indice]
                        if indice >= 4:
                            celulas.append(valor.rjust(largura))
                        else:
                            celulas.append(valor.ljust(largura))
                    print(" | ".join(celulas))

        case 4:
            # Lista os usuários cadastrados no sistema, exibindo suas informações de forma organizada.
            if not usuarios:
                # Valida se há usuários cadastrados antes de listar. / Se não houver usuários cadastrados, exibe uma mensagem informando que não há usuários cadastrados.
                print("Nenhum usuário cadastrado.")
            else:
                # Define o cabeçalho da tabela de usuários cadastrados, contendo os títulos das colunas.
                print("------ USUÁRIOS CADASTRADOS ------")

                # Define um dicionário para mapear os tipos de usuário (1, 2, 3) para suas respectivas descrições ("Estudante", "Professor", "Funcionário").
                tipos = {"1": "Estudante", "2": "Professor", "3": "Funcionário"}

                print(
                    f"{'Código':<10} | {'Nome completo':<30} | "
                    f"{'Tipo':<12} | {'Curso ou setor':<20}"
                )
                # Exibe as informações dos usuários cadastrados em formato de tabela, alinhando os valores de acordo com a largura máxima de cada coluna.
                for usuario in usuarios.values():
                    tipo = tipos[usuario["Tipo de usuário"]]
                    # Exibe as informações do usuário, incluindo código, nome completo, tipo de usuário e curso ou setor ao qual está vinculado.
                    print(
                        f"{usuario['codigo']:<10} | "
                        f"{usuario['Nome Completo']:<30} | "
                        f"{tipo:<12} | {usuario['Curso']}"
                    )

        case 5:
            # Solicita a realização de um empréstimo de livro, chamando a função realizar_emprestimo() e passando os dicionários de livros, usuários e a lista de empréstimos como argumentos.
            realizar_emprestimo(livros, usuarios, emprestimos)

        case 6:
            # Solicita a realização de uma devolução de livro, chamando a função realizar_devolucao() e passando os dicionários de livros, usuários, a lista de empréstimos e a lista de devoluções como argumentos.
            realizar_devolucao(livros, usuarios, emprestimos, devolucoes)

        case 7:
            # Solicita a consulta da situação de um livro, chamando a função consultar_livros() e passando o dicionário de livros como argumento.
            consultar_livros(livros)

        case 8:
            # Solicita a consulta do resumo da biblioteca, chamando a função resumo_biblioteca() e passando os dicionários de livros, usuários e a lista de empréstimos como argumentos.
            resumo_biblioteca(livros, usuarios, emprestimos)

        case 9:
            # Solicita a alteração dos dados de um livro, chamando a função alterar_livro() e passando o dicionário de livros como argumento.
            alterar_livro(livros)

        case 10:
            # Solicita a alteração dos dados de um usuário, chamando a função alterar_usuario() e passando o dicionário de usuários como argumento.
            alterar_usuario(usuarios)

        case 11:
            # Solicita a exclusão de um livro, chamando a função excluir_livro
            excluir_livro(livros, emprestimos)

        case 12:
            # Solicita a exclusão de um usuário, chamando a função excluir_usuario
            excluir_usuario(usuarios, emprestimos)

        case 13:
            # Solicita a visualização da matriz de movimentação, chamando a função visualizar_matriz() e passando os dicionários de livros, usuários, a lista de empréstimos e a lista de devoluções como argumentos.
            visualizar_matriz(livros, usuarios, emprestimos, devolucoes)

        case 14: 
            analisar_estatisticas(livros, usuarios, emprestimos, devolucoes)

        case 15:
            # Solicita a exibição do ranking de livros mais emprestados, chamando a função exibir_ranking_livros() e passando os dicionários de livros, empréstimos e devoluções como argumentos.
            exibir_ranking_livros(livros, emprestimos, devolucoes)
            
        case 16:
            consultar_busca_recursiva(livros, usuarios)

        case 17:
            quantidades = [len(emprestimos), len(devolucoes)]
            total = somar_emprestimos_recursivo(quantidades)
            print(f"Total de empréstimos e devoluções: {total}")

        case 18:
            exibir_relatorio_final(livros, usuarios, emprestimos, devolucoes)

        case 0:
            # Finaliza o programa, exibindo uma mensagem de encerramento e saindo do loop principal.
            print("Finalizando programa...")
            break

        case _:
            # Caso o usuário digite uma opção inválida, exibe uma mensagem de aviso e solicita novamente a entrada.
            print("⚠ Opção inválida. Escolha um número de 0 a 18.")
