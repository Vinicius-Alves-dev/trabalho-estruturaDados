class Museu:
    def __init__(self, ano, titulo, descricao):
        self.ano = ano #Ano referente a memória.
        self.titulo = titulo #título da memória
        self.descricao = descricao #Descrição detalhada da memória
        self.proximo = None #referência para o próximo No na lista

#Representa cada elemento do nó da lista encadeada
#guardando uma memória e o ponteiro para o próximo nó

class No:
    #Construtor
    def __init__(self, data):
        self.data = data
        self.next = None


        
#Gerencia toda a lista encadeada de memórias
class ListaEncadeada:

    def __init__(self):
        self.inicio = None
    
    def InserirMemoria(self,data):
        novo_no=No(data)
        #inserir no início
        if self.inicio is None:
            self.inicio=novo_no
            return True
        #se a data de publicação for antes que o incio, adicionar no início
        if novo_no.data.ano < self.inicio.data.ano:
            novo_no.next=self.inicio
            self.inicio=novo_no
            return True

        #inserir do mais velho para o mais novo
        aux=self.inicio
        while aux.next is not None:
            if novo_no.data.ano < aux.next.data.ano:
                    novo_no.next=aux.next
                    aux.next= novo_no
                    return True
            else:
                aux= aux.next
        #Adiciona no final
        aux.next=novo_no
        return True
    def RemoverPorTitulo(self,titulo):
        #Vê se no início existe algo
        if self.inicio is None:
            return False
        #Se existir e for o título, é removido
        elif self.inicio.data.titulo == titulo:
            aux=self.inicio
            self.inicio=aux.next
            aux=None
            return True
        #Procura até achar o título removido
        aux=self.inicio
        while aux.next is not None:
            if aux.next.data.titulo==titulo:
                aux2= aux.next
                aux.next= aux2.next
                aux2=None
                return True
            else:
                aux=aux.next
        #Se não encontrou em nenhum nó, retorna False
        return False

    def BuscarPorTitulo(self,titulo):
        #Busca no início
        if self.inicio is None:
           return None
        elif self.inicio.data.titulo==titulo:
            return self.inicio

        #Percorre até encontrar o título
        aux=self.inicio
        while aux.next is not None and aux.next.data.titulo!=titulo:
            aux=aux.next
        if aux.next is None:
            return None
        return aux.next
    def LerMemoriaPorTitulo(self,titulo):
        #Faz a busca e armazena o valor
        memoria=self.BuscarPorTitulo(titulo)

        #Se não existir, mostra que não encontrou
        if memoria is None:
            print("Memória não encontrada")
        #Se existir, mostra os dados
        else:
            print(memoria.data)

    def ListarMemorias(self):
        if self.inicio is None:
            print("Museu vazio.")
        else:
            aux=self.inicio
            while aux is not None:
                print(f"Ano: {aux.data.ano} | Título: {aux.data.titulo} | Descrição: {aux.data.descricao}")
                aux=aux.next

    # 5. Identificar memória mais antiga
    def mais_antiga(self):
        #verifica se a lista está vaiz antes de tentar acessar atributos de self.inicio.
        if self.inicio is None:
            print("Museu vazio.")
            return #Encerra a execução do método imediatamente.

        #Exibe os dados da memória apontada por self.inicio.
        #Isso assume que a lista está ordenada de forma que o menor ano, o mais antigo, #fica em self.inicio
        print("\n--- MEMÓRIA MAIS ANTIGA ---")
        print("Ano:", self.inicio.data.ano)
        print("Título:", self.inicio.data.titulo)
        print("Descrição:", self.inicio.data.descricao)


# PROGRAMA PRINCIPAL
#Cria um objeto da classe ListaEncadeada para gerenciar as memórias.
museu = ListaEncadeada()

#inicia um loop infinito para o menu ficar ativo até o usuário escolher sair.
while True:

    #Exibe as opções disponíveis para o usuário no terminal.
    print("\n--- MUSEU DE MEMÓRIAS DIGITAIS ---")
    print("1 - Inserir memória")
    print("2 - Buscar memória")
    print("3 - Remover memória")
    print("4 - Listar memórias")
    print("5 - Identificar memória mais antiga")
    print("0 - Sair")

    #ler a escolha do usuário como string
    opcao = input("Escolha uma opção: ")

    #opção 1 que insere uma nova memória.
    if opcao == "1":

        #Tenta converter o ano para inteiro. Se falhar desvia para o "except ValueError".
        try:
            ano = int(input("Ano: "))
            titulo = input("Título: ")
            descricao = input("Descrição: ")

            #chama o método de inserção passando os dados coletados.
            nova_memoria = Museu(ano, titulo, descricao)
            museu.InserirMemoria(nova_memoria)

        #Captura erros de valor inválido
        except ValueError:
            print("Ano inválido!") #Evitar que o programa quebre

    #Buscar uma memória existente pelo título.
    elif opcao == "2":

        #proteger a conversão do título informado contra entrada mão númerica.
        try:
            titulo = input("Título que deseja buscar: ")
            memoria = museu.BuscarPorTitulo(titulo) #Busca a memória correspondente ao título.

            #Verifica se a minha busca retornou algum objeto diferente de None.
            if memoria is not None:
                print("\nMemória encontrada!")
                print("Ano:", memoria.data.ano)
                print("Título:", memoria.data.titulo)
                print("Descrição:", memoria.data.descricao)
            
            #Caso o buscar tenha retornado None, nenhuma memória foi achada para aquele #ano.
            else:
                print("Memória não encontrada.")

        #Se o usuário digitar algo que não seja um Título válido.
        except ValueError:
            print("Título inválido!")

    #Remover uma memória pelo título
    elif opcao == "3":

        #Protege a conversão do título contra erro de valor inválido.
        try:
            titulo = input("Título que deseja remover: ")
            removida = museu.RemoverPorTitulo(titulo) #Solicita a remoção da memória de acordo com o título informado
            if removida:
                print("Memória removida com sucesso!")
            else:
                print("Memória não encontrada.")

        #Trata o erro caso o título digitado não possa ser convertido para string.
        except ValueError:
            print("Título inválido!")

    #listar todas as memórias cadastradas.
    elif opcao == "4":
        museu.ListarMemorias()
    #identificar a memória mais antiga armazenada.
    elif opcao == "5":
        museu.mais_antiga()

    #Encerrar o loop infinito caso o usuário digite 0.
    elif opcao == "0":
        print("Encerrando o museu...")
        break
    #Trata qualquer outra entrada diferente de 1 a 5 ou 0.
    else:
        print("Opção inválida!")
