import numpy as np
import matplotlib.pyplot as plt

def funcao_objetivo(x):
    a = 10

    n = len(x)
    somatorio = np.sum(x**2 - a * np.cos(2 * np.pi * x))
    return a * n + somatorio

def fitness(populacao):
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
        size=(tamanho_pop, dimensao)
    )

    return populacao

def selecao(populacao, fitness, tamanho_torneio):
    # Selecao por torneio
    indices_competidores = np.random.choice(len(populacao), tamanho_torneio, replace=False)

    fitness_competidores = fitness[indices_competidores]
    vencedor_local_idx = np.argmax(fitness_competidores)
    vencedor_idx = indices_competidores[vencedor_local_idx]

    return populacao[vencedor_idx]


def crossover_blx_alfa(pai1, pai2, limites, alfa):
    p_min = np.minimum(pai1, pai2)
    p_max = np.maximum(pai1, pai2)

    distancia = p_max - p_min
    limite_inf = p_min - (alfa * distancia)
    limite_sup = p_max + (alfa * distancia)

    filho1 = np.random.uniform(limite_inf, limite_sup)
    filho2 = np.random.uniform(limite_inf, limite_sup)

    # Deixar os filhos dentro dos limites
    filho1 = np.clip(filho1, limites[0], limites[1])
    filho2 = np.clip(filho2, limites[0], limites[1])

    return filho1, filho2

def mutacao_gaussiana(cromossomo, limites, sigma, taxa_mutacao):
    mutante = cromossomo.copy()

    for i in range(len(cromossomo)):
        if np.random.rand() < taxa_mutacao:
            ruido = np.random.normal(0, sigma)
            mutante[i] += ruido
            mutante[i] = np.clip(mutante[i], limites[0], limites[1])

    return mutante

def algoritmo_genetico():
    # Parâmetros
    tamanho_pop = 100
    dimensao = 10
    limites = (-5.12, 5.12)
    alfa = 0.5
    sigma = 0.1
    taxa_mutacao = 0.1
    geracoes = 100

    # Listas para guardar os dados do gráfico
    historico_melhor = []
    historico_media = []

    populacao = cria_pop(tamanho_pop, dimensao, limites)

    for gen in range(geracoes):
        valores_objetivo = np.array([funcao_objetivo(ind) for ind in populacao])
        
        # 2. Salvar os dados desta geração
        historico_melhor.append(np.min(valores_objetivo))
        historico_media.append(np.mean(valores_objetivo))

        fitness_values = fitness(populacao)

        nova_populacao = []
        for _ in range(tamanho_pop // 2):
            pai1 = selecao(populacao, fitness_values, tamanho_torneio=3)
            pai2 = selecao(populacao, fitness_values, tamanho_torneio=3)

            filho1, filho2 = crossover_blx_alfa(pai1, pai2, limites, alfa)

            filho1_mutante = mutacao_gaussiana(filho1, limites, sigma, taxa_mutacao)
            filho2_mutante = mutacao_gaussiana(filho2, limites, sigma, taxa_mutacao)

            nova_populacao.append(filho1_mutante)
            nova_populacao.append(filho2_mutante)

        populacao = np.array(nova_populacao)

    # Pegar o resultado final
    melhor_individuo_idx = np.argmin([funcao_objetivo(ind) for ind in populacao])
    melhor_individuo = populacao[melhor_individuo_idx]
    melhor_fitness = funcao_objetivo(melhor_individuo)

    print(f"Mínimo encontrado: {melhor_fitness:.6f}")

    # ==========================================
    # CÓDIGO DO GRÁFICO (MATPLOTLIB)
    # ==========================================
    plt.figure(figsize=(10, 6))
    
    plt.plot(historico_melhor, label='Melhor Indivíduo (Mínimo)', color='blue', linewidth=2)
    
    plt.plot(historico_media, label='Média da População', color='orange', linestyle='--', alpha=0.8)
    
    plt.title('Evolução do Algoritmo Genético - SEM Elitismo')
    plt.xlabel('Gerações')
    plt.ylabel('Valor da Função de Rastrigin (Menor é Melhor)')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.7)
    
    plt.savefig('grafico_sem_elitismo2.png', dpi=300, bbox_inches='tight')

    return melhor_individuo, melhor_fitness

if __name__ == "__main__": 
    melhor_individuo, melhor_fitness = algoritmo_genetico()
    print(f"Melhor indivíduo: {melhor_individuo}")
    print(f"Melhor fitness: {melhor_fitness}")