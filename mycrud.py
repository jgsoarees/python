class MyCrud:
  def __init__(self, banco):
    import sqlite3
    self.conexao = sqlite3.connect(f'{banco}.sqlite')
    self.cursor = self.conexao.cursor()

  def fechar(self):
    self.conexao.close()

  def criar_tabela(self, campos, tipos, coringa, tabela):
    n = len(campos)
    texto = ''
    for i in range(n):
      texto += f'{campos[i]} {tipos[i]} {coringa[i]}, '

    sql = f'''
      create table if not exists {tabela}(
        id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
        {texto[:-2]}
      );
    '''
    self.cursor.execute(sql)
    print('criado com sucesso...')

  def ler(self, tabela):
    sql = f'select * from {tabela};'

    self.cursor.execute(sql)
    resultados = self.cursor.fetchall()
    return resultados

  def inserir(self, campos, valores, tabela):
    
      texto_campos = ', '.join(campos)
      coringas = ', '.join(['?'] * len(valores))
      
      sql = f'''
        insert into {tabela}({texto_campos})
        values({coringas});
      '''
      self.cursor.execute(sql, valores)
      self.conexao.commit()
      print('dados iseridos com sucesso...')

  def alterar(self,campos, valores, pk, tabela):
    
      texto = ''

      for campo in campos:
        
        texto += f'{campo} = ?, '

      sql = f'''
          update {tabela}
          set {texto[:-2]}
          where id=?;
    '''
      
      valores.append(pk)  
      self.cursor.execute(sql, valores)
      self.conexao.commit()
      print('dados alterados com sucesso...')

  def deletar(self, pk, tabela):
    sql = f'''
      delete from {tabela}
      where id=?;
    '''
    self.cursor.execute(sql, [pk])
    self.conexao.commit()
    print('Os dados foram deletados...')
