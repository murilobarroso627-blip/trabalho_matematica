# Calculadora Python + C

Projeto de estudo que integra Python e C: a interface é executada em Python e as operações matemáticas são implementadas em C, compiladas como uma biblioteca compartilhada e carregadas com `ctypes`.

## Tecnologias

- Python 3
- C
- GCC
- Biblioteca padrão do Python: `ctypes` e `unicodedata`
- Biblioteca matemática de C: `math.h`
- Linux (biblioteca compartilhada `.so`)

## Estrutura

```text
menu.py        # interface e entrada de dados em Python
calculadora.c  # funções matemáticas implementadas em C
.gitignore     # ignora a biblioteca .so e caches gerados localmente
```

## Como compilar e executar

No Linux, dentro da pasta do projeto:

```bash
gcc -shared -fPIC -o calculadora.so calculadora.c -lm
python3 menu.py
```

O arquivo `calculadora.so` é gerado localmente e, por isso, não é versionado. Sempre que `calculadora.c` for alterado, compile-o novamente.

## Conceitos praticados

- Separação entre interface e operações matemáticas.
- Criação de funções em C.
- Compilação de uma biblioteca compartilhada.
- Carregamento de código C com `ctypes.CDLL`.
- Definição de tipos de parâmetros e retorno entre Python e C.
- Tratamento de entrada numérica no terminal.

## Operações disponíveis em C

O arquivo `calculadora.c` contém funções para:

- soma, subtração, multiplicação e divisão;
- potência e radiciação;
- áreas e perímetros de figuras geométricas;
- cálculo de delta e raízes de uma equação quadrática;
- fatorial.

## Estado atual e limitações

Este é um projeto em desenvolvimento. Antes de a interface poder iniciar corretamente, há uma incompatibilidade entre os nomes das funções: `menu.py` procura `raiz_quadrada`, enquanto `calculadora.c` define `radiciacao`. Esse nome precisa ser padronizado no código.

Há também partes antigas e experimentais no menu, inclusive trechos comentados. Elas podem ser reorganizadas à medida que novas operações forem conectadas à interface.

## Próximos passos sugeridos

- Padronizar os nomes das funções usadas pelo Python e pelo C.
- Criar um menu menor, dividido por funções.
- Validar casos como divisão por zero e coeficiente `a = 0` em equações quadráticas.
- Corrigir e testar a implementação de fatorial.
- Adicionar testes para as funções matemáticas.
