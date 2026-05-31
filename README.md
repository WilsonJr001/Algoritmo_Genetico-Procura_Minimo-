Otimização da Função de Rastrigin via Algoritmo Genético

Este repositório contém a implementação em Python de um Algoritmo Genético de Codificação Real (RCGA) desenvolvido para encontrar o ponto mínimo global da Função de Rastrigin. O projeto foca em contornar o problema de convergência prematura em superfícies multimodais utilizando operadores matemáticos contínuos.
Arquitetura do Algoritmo

O algoritmo foi estruturado abandonando o genótipo binário tradicional para garantir maior eficiência computacional e precisão no espaço contínuo. As principais características do modelo incluem:

    Representação Genotípica: Vetores de coordenadas de números reais (10 dimensões).

    Função de Avaliação (Fitness): Ordenação por ranqueamento para evitar o domínio de "super-indivíduos".

    Seleção: Seleção por Torneio Estocástico para controle da pressão de seleção.

    Cruzamento (Crossover): Operador exploratório Blend Crossover (BLX-α) com α=0.5.

    Mutação: Mutação Gaussiana para preservação da diversidade genética e fuga de mínimos locais.

    Sobrevivência: Mecanismo de Elitismo para garantir a preservação da melhor solução encontrada e manter a convergência monotônica.

Requisitos do Sistema

    Python 3.x

    NumPy (para operações matemáticas vetorizadas)

    Matplotlib (para geração dos gráficos de convergência)

No ambiente Linux (Ubuntu / Pop!_OS), caso deseje visualizar as janelas de gráficos em tempo real, certifique-se de ter o pacote Tkinter instalado no sistema operacional:
Bash

sudo apt install python3-tk

Como Executar

    Clone este repositório para a sua máquina local.

    Crie e ative um ambiente virtual na raiz do projeto:

Bash

python3 -m venv env_ag
source env_ag/bin/activate

    Instale as dependências necessárias:

Bash

pip install numpy matplotlib

    Execute o script principal:

Bash

python LogicaAG.py

O algoritmo imprimirá o valor do mínimo encontrado no terminal e irá gerar/salvar automaticamente o gráfico de convergência (grafico_com_elitismo.png) na mesma pasta do projeto, comparando o histórico da melhor solução com a média da população ao longo das gerações.
Estrutura do Repositório

    LogicaAG.py: Código-fonte principal com a implementação do Algoritmo Genético.

    LogicaAG_SemElitismo.py: Versão alternativa do código desenvolvida para gerar dados comparativos sobre o impacto do elitismo estrutural.

    Relatorio.tex: Arquivo fonte em LaTeX contendo a fundamentação teórica e a análise de resultados (formato IEEE).

    grafico_com_elitismo.png / grafico_sem_elitismo.png: Resultados visuais gerados pela execução do algoritmo.

Autoria

Desenvolvido por Wilson J. C. Lopes Júnior.

Trabalho acadêmico do curso de Engenharia de Computação.

Universidade Federal de Itajubá (UNIFEI) - Campus Itabira.
