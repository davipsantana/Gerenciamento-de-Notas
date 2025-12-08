alunos = {}
try:    
    n = int(input("Quantos alunos deseja cadastrar: "))
except ValueError:      
    print("Valor digitado invalido, por favor digite a quantidade em numeral de jovens que deseja cadastrar")
    n = 0
        
for i in range(n):
    print(f"Cadastro de alunos {i + 1} de {n}:")
    
    nome = input("Digite o nome do aluno: ").strip()
    
    n1 = 0.0
    n2 = 0.0
    
    try:
        n1 = float(input("Digite a primeira nota: "))
        n2 = float(input("Digite a segunda nota: "))
    except ValueError:
        print("Entrada invalida. As notas foram definidas como 0.0.")
    
    alunos[nome] = [n1, n2]

print("---------------------------------------------------------")
print(f"| {'NOME':<15} | {'N1':<4} | {'N2':<4} | {'MÉDIA':<5} | {'SITUAÇÃO':<10} |")
print("---------------------------------------------------------")

for nome, notas in alunos.items():
        n1 = notas[0]
        n2 = notas[1]

        media = (n1 + n2 ) / 2
    
        if media >= 60:
            situacao = "Aprovado"
        elif media < 60 and media > 30:
            situacao = "Recuperação"
        elif media < 30:
            situacao = 'Reprovado'
            
    
        print(f"| {nome:<15} | {n1:<4.1f} | {n2:<4.1f} | {media:<5.1f} | {situacao:<10} |")

print("---------------------------------------------------------")