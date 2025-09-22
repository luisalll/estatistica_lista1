import csv
import statistics

with open("funcionarios.csv", 'r') as file:
    csvreader = csv.reader(file)

    #Colunas (para registrar as informações de cadastro)
    colunas = next(csvreader)   #Pulando a primeira linha (nomes das colunas)

    salarios = []
    quantidade = 0
    idade_jovem = 1000
    max_filhos = 0
    quantidade_filhos = []

    for row in csvreader:
        #Contando a quantidade de funcionários
        quantidade = quantidade + 1

        #Para média, variância e desvio padrão
        salario = int(row[1])
        salarios.append(salario)

        #Para achar o funcionário mais jovem
        idade = int(row[2])
        if (idade < idade_jovem):
            idade_jovem = idade

        #Para achar o número máximo de filhos / moda de filhos
        filhos = int(row[4])

        quantidade_filhos.append(filhos)

        if (filhos > max_filhos):
            max_filhos = filhos

    #I. Quantidade de funcionários e informaçoes que contam no cadstro 
    print("I. Existem ", quantidade ," funcionarios")
    print("   As informacoes cadastradas sao: " + (", ".join(colunas)))


    #II. Média, variância e desvio padrão dos salários
    media = statistics.mean(salarios)
    variancia = statistics.pvariance(salarios)
    desvio_padrao = statistics.stdev(salarios)

    print("II. Media :", media, ", Variancia: ", variancia, " e Desvio padrao: ", desvio_padrao)

    #III. Funcionário mais jovem
    print("III. O funcionario mais jovem tem ", idade_jovem, " anos")

    #IV. Número máximo de filhos
    print("IV. O numero maximo de filhos e: ", max_filhos)

    #V. Moda de filhos
    moda = statistics.mode(quantidade_filhos)
    print("V. A quantidade de filhos mais comum e: ", moda)