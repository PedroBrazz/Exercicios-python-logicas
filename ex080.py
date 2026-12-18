aluno = dict()
aluno['nome'] = str(input('Nome: '))
aluno['media'] = float(input(f'Média de {aluno["nome"]}: '))
if aluno['media'] >= 6:
    aluno['situação'] = 'aprovado'
else:
    aluno['situação'] = 'reprovado'

print(f'O {aluno ["nome"]} tem uma média de {aluno["media"]} com isso esta {aluno["situação"]}')