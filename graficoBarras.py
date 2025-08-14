import matplotlib.pyplot as plt
categorias = ['a','b','c','d','e']
valores= [2,4,6,8,10]

cores = ['red','blue','green','brown','black']
plt.bar(categorias,valores,color = cores)
plt.title("Grafico de barras")
plt.xlabel("Categorias")
plt.xlabel("Valores")
plt.show()  