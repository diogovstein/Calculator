'''
programa que recebe dois numeros qualquer e mostra o resultado da soma,subtração
divisão, multiplicação e potencia 
'''
#escopo de variaveis
v1=0.0
v2=0.0
# variavel de saida
soma=0.0
subi=0.0
mult=0.0
divi=0.0
poti=0.0
#entradas do usuario
v1=float(input('informe o primeiro valor: '))
v2=float(input("informe o segundo numero: "))
#metodos matematicos 
soma=v1+v2
subi=v1-v2
multi=v1*v2
divi=v1/v2
poti=v1**v2
#saidas
print(f'o resultado da soma entre {v1}+{v2}: {soma}')
print(f'o resultado da subtração entre {v1}-{v2}: {subi}')
print(f'o resultado da multiplcação entre {v1}*{v2}: {multi}')
print(f'o resultado da divisão entre {v1}/{v2}: {divi}')
print(f'o resultado da potencia entre {v1}**{v2}: {poti}')

