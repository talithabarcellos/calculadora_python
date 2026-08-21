nome = input ('Seja bem vinda(o)!\nVamos calcular\n')
def escolher_numero():
  num_1 = float(input('Digite o primeiro número: '))
  num_2 = float(input('Digite o segundo número: '))
  return num_1, num_2

def soma(a,b):
  somar = a + b
  return somar

def subtracao(a,b):
  menos = a - b
  return menos

def multiplica(a,b):
  vezes = a * b
  return vezes

def divisao(a,b):
  divide = a / b
  return divide

def resto_div(a,b):
  resto = a % b
  return resto

def main ():
  num_1, num_2 = escolher_numero()
  sair = 'n'
  while (sair!='s'):
    menu = input('\nDigite a operação que deseja realizar (+,-,*,/ ou %) \n>
    while ((menu != '+') and (menu != '-') and (menu != '*') and (menu != '>
      print('Operação inválida')
      menu = input('\nDigite a operação que deseja realizar (+,-,*,/ ou %) >


    if (menu == '+'):
      resultado = soma(num_1,num_2)
      print(num_1, '+', num_2, '=', resultado)
    elif (menu == '-'):
      resultado = subtracao(num_1,num_2)
      print(num_1, '-', num_2, '=', resultado)
    elif (menu == '*'):
      resultado = multiplica(num_1,num_2)
      print(num_1, '*', num_2, '=', resultado)
    elif (menu == '/'):
      resultado = divisao(num_1,num_2)
      print(num_1, '/', num_2, '=', resultado)
    elif (menu == '%'):
      resultado = resto_div(num_1,num_2)
      print('o resto da divisão de ', num_1, 'por ', num_2, 'é', resultado)
    elif (menu == 't'):
      num_1, num_2 = escolher_numero()
      print('Números alterados')

    if (menu != 't' ):
      sair = input('Deseja sair? (s/n) \n')
      while (sair != 's' and sair != 'n'):
        print('Resposta inválida')
        sair = input('Deseja sair? (s/n) \n')
      if (sair == 's'):
        print('Até a próxima!')

main()