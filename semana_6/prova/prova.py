import csv

# calcula a media da turma
def calcular_medias(matriz: list) -> list:

    media = []
    
    for linha in range(len(matriz)):
        soma = 0.0
        for coluna in range(3):
            soma += matriz[linha][coluna]
        media.append(soma/3)

    return media

# classifica se o cara é burro ou normal
def classificar_situacao(media: float) -> str:

    if media >= 7:
        return "APROVADO"
    else:
        return "RECUPERAÇÃO"

# faz o txt
def gerar_relatorio_txt(nomes: list, medias: list, nome_arquivo: str):

    soma = 0
    
    for i in range(len(medias)):
        soma += medias[i] 
    media_geral = soma/len(medias)
    
    with open(nome_arquivo, "w", encoding="utf-8") as arq:
        arq.write("Nome\t\t  Média    Situação\n")
        arq.write("-" * 40 + "\n")

        for i in range(len(nomes)):
            situacao = classificar_situacao(medias[i])
            arq.write(f"{nomes[i]:20}{medias[i]:.1f}    {situacao}\n")
        arq.write("-" * 40 + "\n")
        arq.write(f"MÉDIA GERAL --> {media_geral:.1f}")
        
# módulo do arquivo
def main():
    vetor_nomes = []
    matriz_notas = []
    
    with open(r"notas_alunos.csv", "r", encoding="utf-8", newline="") as arq:
        leitor = csv.reader(arq)
        header = next(leitor)

        for linha in leitor:
            vetor_nomes.append(linha[0])
            nota = []
            
            for n in linha[1:]:
                nota.append(float(n))
            matriz_notas.append(nota)

    # pega a media da turma
    media = calcular_medias(matriz_notas)

    # gera o txt
    gerar_relatorio_txt(vetor_nomes, media, "relatorio.txt")

if __name__ == "__main__":
    main()
