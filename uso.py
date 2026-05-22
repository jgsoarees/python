from mycrud import MyCrud

my_crud = MyCrud('erp')

                                                               #CRIA TABELA CLIENTES

campos = ['nome', 'idade']
tipos = ['TEXT', 'INTEGER']
coringa = ['NOT NULL', '']
tabela = 'clientes'

my_crud.criar_tabela(campos, tipos, coringa, tabela)
print(my_crud.ler(tabela))
                                                               #CRIA TABELA FORNECEDORES

campos = ['fornecedor', 'cnpj','telefone']
tipos = ['TEXT', 'TEXT', 'TEXT']
coringa = ['NOT NULL', 'NOT NULL', 'NOT NULL']
tabela = 'fornecedores'

my_crud.criar_tabela(campos, tipos, coringa, tabela)
print(my_crud.ler(tabela))

                                                              #INSERIR CLIENTES
my_crud.inserir(
    ['nome', 'idade'],
    ['João', 20],
    'clientes'
)
                                                               #INSERIR FORNECEDORES

my_crud.inserir(
    ['fornecedor', 'cnpj', 'telefone'],
    ['Informática DVD', '1033333', '249813409'],
    'fornecedores'
)
                                                               #ALTERAR CLIENTES

my_crud.alterar(
    ['nome', 'idade'],
    ['Mike', '23',],
    4,
    'clientes'
)
                                                               #ALTERAR FORNECEDORES
my_crud.alterar(
    ['fornecedor', 'cnpj', 'telefone'],
    ['Empresa 3', '33333333333', '33333333'],
    3,
    'fornecedores'
)
                                                                #DELETA CLIENTES
my_crud.deletar(3, 'clientes')

                                                                #DELETA FORNECEDORES

my_crud.deletar(3, 'fornecedores')


    
print(my_crud.ler('fornecedores'))
print(my_crud.ler('clientes'))





my_crud.fechar()
