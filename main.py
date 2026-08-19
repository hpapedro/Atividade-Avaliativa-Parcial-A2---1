class Livro:
    def __init__(self, codigo, titulo, autor, ano, status="Disponível"):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.status = status

    def emprestar(self):
        if self.status == "Emprestado":
            raise Exception(f"O livro '{self.titulo}' já está emprestado!")
        self.status = "Emprestado"

    def devolver(self):
        if self.status == "Disponível":
            raise Exception(f"O livro '{self.titulo}' já está disponível no acervo!")
        self.status = "Disponível"

    def exibir_dados(self):
        return {
            "codigo": self.codigo,
            "titulo": self.titulo,
            "autor": self.autor,
            "ano": self.ano,
            "status": self.status
        }
    
#A classe Livro vai servir como um molde para criar e controlar cada exemplar do sistema
#class livro - declara a classe e difine os valores e comportamente que cada livro terá 
#def __init__(self,...) é o metodo construtor, que é executado automaticamente ao instanicar um novo livro para preencher seus atributos 
#self - representa uma instancia especifica que vai ser manipulada na memoria garantido a alteração dos dados de um livro não altere os outros 
#status disponivel - define um valor padrão para o status caso nenhum seja informado durante o cadastro 
#def emprestar(self) - é o metodo responsável por alterar o status para "Emprestado", e caso o livro já esteja emprestado, dispara um erro para bloquear a operação 
#def devolver(self) é responsavel por alterar o status para DISPONIVEL, caso o livreo já esteja no acervo, vai disparar o mesmo erro
#def exibir_dados(self) retorna todos os atributos do livro organizados no formato dicionário({"chave": valor})

biblioteca = []

def buscar_livro(codigo):
    for livro in biblioteca:
        if livro.codigo == codigo:
            return livro
    raise Exception(f"Livro com o código {codigo} não foi encontrado no sistema.")

#biblioteca =[] Cria uma lista principal vazia no escopo global, basicamente funciona como um banco de dados, em memoria RAM que ira armazena todos os objetos na classe LIVRO
#ded buscar_livro(codigo) vai declarar a funcao reposanvel por localizar um livro especifico a partir do seu numero de ideitificação que é o codigo
#for livro in biblioteca: estrutura de repetição que percorre a lsita item por item, associante temporiamente cada objeto Livro cadastrado à variavel livro
#if livro.codigo == codigo: Estrutura de decisão que compara o código do livro atual da iteração com o códgigo forcecido na busv
#return livro - retorna a instacia do livro encontrado e interope a execucao da funcao assim que o codigo correspondente for identificado
#raise Execpetion - dspara um erro com mensagem personlizada caso o laço percorra toda a lista e não encontre nenhum livro com código informado

def cadastrar_livro():
    try:
        codigo = int(input("Digite o código do livro: "))
        # Verifica se o código já existe para evitar duplicatas
        for livro in biblioteca:
            if livro.codigo == codigo:
                print("Erro: Já existe um livro cadastrado com este código.")
                return
        
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor do livro: ")
        ano = int(input("Digite o ano de publicação: "))
        
        novo_livro = Livro(codigo, titulo, autor, ano)
        biblioteca.append(novo_livro)
        print(f"Livro '{titulo}' cadastrado com sucesso!")
    except ValueError:
        print("Erro: Código e Ano devem ser valores numéricos inteiros.")

def listar_livros():
    if not biblioteca:
        print("A biblioteca está vazia. Nenhum livro cadastrado.")
        return

    print("\n--- ACERVO DA BIBLIOTECA ---")
    for livro in biblioteca:
        dados = livro.exibir_dados()
        print(f"Código: {dados['codigo']} | Título: {dados['titulo']} | Autor: {dados['autor']} | Ano: {dados['ano']} | Status: {dados['status']}")

def consultar_livro():
    try:
        codigo = int(input("Digite o código do livro para consulta: "))
        livro = buscar_livro(codigo)
        dados = livro.exibir_dados()
        print("\n--- DADOS DO LIVRO ---")
        print(f"Código: {dados['codigo']}")
        print(f"Título: {dados['titulo']}")
        print(f"Autor: {dados['autor']}")
        print(f"Ano: {dados['ano']}")
        print(f"Status: {dados['status']}")
    except ValueError:
        print("Erro: O código digitado deve ser um número inteiro.")
    except Exception as erro:
        print(f"Erro: {erro}")

def realizar_emprestimo():
    try:
        codigo = int(input("Digite o código do livro para empréstimo: "))
        livro = buscar_livro(codigo)
        livro.emprestar()
        print(f"Empréstimo do livro '{livro.titulo}' realizado com sucesso!")
    except ValueError:
        print("Erro: O código digitado deve ser um número inteiro.")
    except Exception as erro:
        print(f"Erro: {erro}")

def realizar_devolucao():
    try:
        codigo = int(input("Digite o código do livro para devolução: "))
        livro = buscar_livro(codigo)
        livro.devolver()
        print(f"Devolução do livro '{livro.titulo}' realizada com sucesso!")
    except ValueError:
        print("Erro: O código digitado deve ser um número inteiro.")
    except Exception as erro:
        print(f"Erro: {erro}")

def excluir_livro():
    try:
        codigo = int(input("Digite o código do livro a ser excluído: "))
        livro = buscar_livro(codigo)
        biblioteca.remove(livro)
        print(f"Livro '{livro.titulo}' removido do sistema com sucesso!")
    except ValueError:
        print("Erro: O código digitado deve ser um número inteiro.")
    except Exception as erro:
        print(f"Erro: {erro}")

# ==========================================
# ETAPA 4: MENU INTERATIVO E FLUXO PRINCIPAL
# ==========================================

def menu():
    """Exibe o menu de opções e processa as escolhas do usuário em loop contínuo."""
    while True:
        print("\n" + "=" * 35)
        print("   SISTEMA DE GERENCIAMENTO DE LIVROS")
        print("=" * 35)
        print("1. Cadastrar livro")
        print("2. Consultar livro")
        print("3. Listar todos os livros")
        print("4. Realizar empréstimo")
        print("5. Realizar devolução")
        print("6. Excluir livro")
        print("7. Encerrar sistema")
        print("=" * 35)

        opcao = input("Escolha uma opção (1-7): ").strip()

        if opcao == "1":
            cadastrar_livro()
        elif opcao == "2":
            consultar_livro()
        elif opcao == "3":
            listar_livros()
        elif opcao == "4":
            realizar_emprestimo()
        elif opcao == "5":
            realizar_devolucao()
        elif opcao == "6":
            excluir_livro()
        elif opcao == "7":
            print("\nEncerrando o sistema da biblioteca. Até logo!")
            break
        else:
            print("Opção inválida! Digite um número de 1 a 7.")

# Ponto de entrada padrão da aplicação em Python
if __name__ == "__main__":
    menu()