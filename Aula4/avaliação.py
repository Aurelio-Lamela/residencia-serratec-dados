# Criar um algoritmo para reserva de assentos em um cinema. No nosso exemplo a sala de cinema
# deverá possuir dez filas com doze assentos totalizando cento e vinte assentos.
# Obs: O programa deverá funcionar até que for digitado um valor de assento negativo. Depois
# da finalização do programa, deverá ser exibido a quantidade e o percentual de assentos que
# foram reservados e não reservados. Cada assento reservado tem o custo de R$ 25,00. Exibir
# o total geral arrecado ao encerrar o programa.
# No começo do programa todos os assentos deverão ser inicializados com zeros(0).
# O zero(0) indicará que o assento não foi ocupado.


#inicializa a sala com 10 filas(linhas) e 12 assentos(colunas) com o valor 0
assentos = [[0 for _ in range(12)] for _ in range(10)]
#variáveis de controle.
reservados = 0
assentos_totais = 120
arrecadado = 0

#apresentação e intrução de sistema.
print("Bem-vindo ao nosso sistema!")
print("Digite o número da fila (0 a 9) e o número do assento (0 a 11) para reservar um assento.")
print("Digite um numero negativo para encerrar.")


#Estrura de repetição para receber os dados do usuário.
while True:
    try:
        fila = int(input("Digite o número da fila (0 a 9): "))
        assento = int(input("Digite o número do assento (0 a 11): "))
#Encerra o programa caso o usuário digite um valor negativo para o assento.
        if assento < 0:
            break

#Verifica se a fila e o assento informados estão dentro dos limites da sala
        if 0 <= fila < 10 and 0 <= assento < 12:
          
 #Verifica se o assento selecionado está disponivel.   
            if assentos[fila][assento] == 0:
#Marca o assento como ocupado,atualiza a quantidade e arrecadação.         
                assentos[fila][assento] = 1
                reservados += 1
                arrecadado += 25
                print("Assento reservado com sucesso!")
            else:
                print("Assento já reservado.")
        else:
            print("Valores inválidos. Digite novamente.")
    except ValueError:
        print("Entrada inválida. Digite números inteiros.")

# Ao finalizar o programa, serão exibidos:
# A quantidade de assentos reservados e não reservados;
# O percentual de ocupação e disponibilidade da sala;
# O valor total arrecadado com as reservas.

print(f"Quantidade de assentos reservados: {reservados}")
print(f"Quantidade de assentos não reservados: {assentos_totais - reservados}")
print(f"Percentual de assentos reservados: {(reservados / assentos_totais) * 100:.2f}%")
print(f"Percentual de assentos não reservados: {((assentos_totais - reservados) / assentos_totais) * 100:.2f}%")
print(f"Total arrecadado: R$ {arrecadado:.2f}")