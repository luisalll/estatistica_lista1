import statistics
import matplotlib.pyplot as plt

erros = [8, 11, 8, 12, 14, 13, 11, 14, 14, 5, 
         6, 10, 14, 19, 6, 12, 7, 5, 8, 8, 
         10, 16, 10, 12, 12, 8, 11, 6, 7, 12, 
         7, 10, 14, 5, 12, 7, 9, 12, 11, 9,
         14, 8, 14, 8, 12, 10, 12, 22, 7, 15]

dias = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
        11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
        21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
        31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
        41, 42, 43, 44, 45, 46, 47, 48, 49, 50]

#I. Represente os dados graficamente (dias versus erros)
plt.plot(dias, erros)
plt.xlabel('Dias')
plt.ylabel('Erros')
plt.title("Relação de erros/dia")

plt.show()

#II. Média, mediana e moda
media = statistics.mean(erros)
mediana = statistics.median(erros)
moda = statistics.mode(erros)

#III. Variância e desvio padrão
varianca = statistics.pvariance(erros)
desvio_padrao = statistics.stdev(erros)

print("II. Media: ", media ,", Mediana: ", mediana ,", Moda: ", moda, "\n"
      "III. Variancia: ", varianca, "Desvio Padrao: ", desvio_padrao)
