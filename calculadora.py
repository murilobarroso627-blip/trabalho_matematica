import unicodedata

def verificar_input(prompt):
    opcao_digitada = input(f"{prompt}\n").lower()
    
    opcao_digitada = unicodedata.normalize("NFC", str(opcao_digitada)).strip()
    if not opcao_digitada:
        return None

    for caractere in opcao_digitada:
        if caractere == " ":
            continue
        if not caractere.isalpha():
            return None
        if not unicodedata.name(caractere, "").startswith("LATIN "):
            return None

    return opcao_digitada





while True:
    print("=============================")
    print("        CALCULADORA          ")
    print("=============================")

    print("Qual area você quer entrar?")
    print("1 - Aritmética")
    print("2 - Algebra")
    print("3 - Geometria")
    print("4 - Probabilidade e estatistica")
    print("5 - Sair")
    opcao = verificar_input("Digite o nome da opção desejada")
    match opcao:
        case "aritmetica" | "1":
            while True:
                print("1 - Operações e Divisibilidade")
                print("2 - Razão e proporção")
                print("3 - Ir para outra area")
                opcao1 = verificar_input("Digite o nome da opção desejada")
                match opcao1:
                    case "operacoes" | "divisibilidade" | '1':
                        while True:
                            print("1 - Soma")
                            print("2 - Subtração")
                            print("3 - Divisão")
                            print("4 - Multiplicação")
                            print("5 - Ir para outra pagina")
                            print("6 - Voltar para a area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "pagina":
                                    print("1 - MMC (Minino Multiplo Comum)")
                                    print("2 - MDC (Maximo Divisor Comum)")
                                    print("3 - Criterios de divisibilidade")
                                    print("4 - Voltar para a outra pagina")
                                    opcao3 = verificar_input("Digite o nome da opção desejada")
                                    match opcao3:
                                        case "voltar":
                                            break
                    case "razao":
                        while True:
                            print("1 - Comparação entre grandezas")
                            print("2 - Regra de três simples")
                            print("3 - Regra de três composta (3 linhas)")
                            print("4 - Matematica financeira")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "financeira":
                                    print("1 - Juros simples")
                                    print("2 - Juros compostos")
                                    print("3 - Voltar para a area")
                                    opcao3 = verificar_input("Digite o nome da opção desejada")
                                    match opcao3:
                                        case "voltar":
                                            break
                    case "outra":
                        break    
        case "algebra":
            while True:
                print("1 - Algebra elementar")
                print("2 - Funções")
                print("3 - Algebra Linear")
                print("4 - Sequencias e Progressoes")
                print("5 - Ir para outra area")
                opcao1 = verificar_input("Digite o nome da opção desejada")
                match opcao1: 
                    case "elementar":
                        while True:
                            print("1 - Expressoes algebricas")
                            print("2 - Produtos Notaveis")
                            print("3 - Fatoração")
                            print("4 - Equações e Inequações")
                            print("5 - Sistemas Lineares")
                            print("6 - Voltar para area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "voltar":
                                    break    
                    case "funcoes":
                        while True:
                            print("1 - Funções do 1º grau")
                            print("2 - Funções do 2º grau")
                            print("3 - Funções exponenciais")
                            print("4 - Funções logaritmicas")
                            print("5 - Voltar para area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "voltar":
                                    break
                    case "linear":
                        while True:
                            print("1 - Matrizes")
                            print("2 - Determinantes")
                            print("3 - Voltar para area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "voltar":
                                    break
                    case "progressoes":
                        while True:
                            print("1 - Progressão Aritmética")
                            print("2 - Progressão Geométrica")
                            print("3 - Voltar para area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "voltar":
                                    break
                    case "outra":
                        break
        case "geometria":
            while True:
                print("1 - Geometria Plana")
                print("2 - Geometria Espacial")
                print("3 - Ir para outra area")
                opcao1 = verificar_input("Digite o nome da opção desejada")
                match opcao1:
                    case "plana":
                        while True:
                            print("1 - Triângulos")
                            print("2 - Quadriláteros")
                            print("3 - Polígonos")
                            print("4 - Circunferência e Círculo")
                            print("5 - Voltar para area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "voltar":
                                    break
                    case "espacial":
                        while True:
                            print("1 - Prismas e Pirâmides")
                            print("2 - Cilindros e Cones")
                            print("3 - Esferas")
                            print("4 - Voltar para area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "voltar":
                                    break
                    case "outra":
                        break
        case "probabilidade":
            while True:
                print("1 - Probabilidade")
                print("2 - Estatística")
                print("3 - Ir para outra area")
                opcao1 = verificar_input("Digite o nome da opção desejada")
                match opcao1:
                    case "probabilidade":
                        while True:
                            print("1 - Probabilidade de eventos simples")
                            print("2 - Probabilidade de eventos compostos")
                            print("3 - Voltar para area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "voltar":
                                    break
                    case "estatistica":
                        while True:
                            print("1 - Medidas de tendência central")
                            print("2 - Medidas de dispersão")
                            print("3 - Voltar para area")
                            opcao2 = verificar_input("Digite o nome da opção desejada")
                            match opcao2:
                                case "voltar":
                                    break
                    case "outra":
                        break
        case "sair":
            print("Saindo do programa...")
            break

print("Muito obrigado por utilizar a calculadora! Até a próxima!")






















