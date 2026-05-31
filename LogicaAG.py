import numpy as np

def funcao_objetivo(x):
    a = 10

    n = len(x)
    somatorio = np.sum(x**2 - a * np.cos(2 * np.pi * x))
    return a * n + somatorio

def fitness():
    # O fitness sera feito através de um ranking do melhor individuo para o pior
    scores = np.array([funcao_objetivo(ind) for ind in populacao])
    tamanho_pop = len(populacao)
    fitness = np.zeros(tamanho_pop)

    # O np.argsort retorna os indices do melhor para o pior
    indices_ordenados = np.argsort(scores)

    for rank, idx in enumerate(indices_ordenados):
        fitness[idx] = tamanho_pop - rank

    return fitness

def cria_pop(tamanho_pop, dimensao, limites):
    limite_inferior = limites[0]
    limite_superior = limites[1]

    populacao = np.random.uniform(
        low=limite_inferior, 
        high=limite_superior, 
        size=(pop_size, dimensions)
    )

    return populacao






# Testando com a origem (deve retornar 0.0)
individuo_perfeito = np.array([0.0, 0.0])
print(f"Fitness do ótimo global: {funcao_objetivo(individuo_perfeito)}")

# Testando um ponto aleatório
individuo_aleatorio = np.array([1.5, -2.1])
print(f"Fitness de um ponto aleatório: {funcao_objetivo(individuo_aleatorio)}")