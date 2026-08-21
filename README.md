# Calculadora_python

## Descrição:
Calculadora desenvolvida em Python com execução através de um script Shell.

## Tecnologias utilizadas:
- Python
- Shell Script

## Como executar o arquivo .sh:
Para a execução correta do programa, os arquivos `abrir_calculadora.sh` e `calculadora.py` precisam estar na mesma pasta.

Para isso, no terminal, acesse a pasta do projeto e execute o comando:
```bash
bash abrir_calculadora.sh
```

### O que o arquivo .sh faz?
O arquivo 'abrir_calculadora.sh' foi criado com o intuito de facilitar a execução da calculadora que foi criada em Python.

Ao ser executado, o script:
1. Exibe uma mensagem de boas-vindas;
2. Informa o objetivo do programa;
3. Informa o diretório atual;
4. Lista para o usuário os arquivos presentes na pasta;
5. Executa o arquivo `calculadora.py` utilizando o Python 3.

## Explicação do código em Python:
Esse código é organizado em diferentes funções, de modo que fique mais organizado e facilite a visualização.

### Escolha dos números:
Essa função solicita ao usuário dois números e os converte para o tipo `float`.
Em seguida, retorna esses dois números para serem utilizados nas operações da calculadora.

### Funções matemáticas:
O programa possui uma função para cada operação:
- `soma()` realiza a soma;
- `subtracao()` realiza a subtração;
- `multiplica()` realiza a multiplicação;
- `divisao()` realiza a divisão;
- `resto_div()` calcula o resto da divisão.

### Alteração dos números:
O programa possui a opção `t`, que permite ao usuário informar novos números durante a execução.
Ao selecionar essa opção, a função `escolher_numero()` é chamada novamente.

### Função `main()`:
A função `main()` controla a execução da calculadora. 
Ela obtém os números, apresenta o menu de operações e, de acordo com a opção escolhida, chama a função correspondente para realizar o cálculo.

### Encerramento do programa:
Após realizar uma operação, o programa pergunta se o usuário deseja sair. 
São aceitas as opções `s` para sair e `n` para continuar. 
Caso seja informada uma opção diferente, o programa solicita uma nova resposta