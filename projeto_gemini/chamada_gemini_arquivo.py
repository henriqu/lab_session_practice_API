import pandas as pd
from projeto_gemini.clients.gemini_client import gemini_generate

def salvar_resposta_em_txt(resposta: str, caminho_saida: str = "projeto_gemini/respostas/resposta_arquivo.txt"):
    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write(resposta)
    print(f"\n✅ Resposta salva em: {caminho_saida}")

def gerar_insights_csv(caminho_arquivo: str):
    df = pd.read_csv(caminho_arquivo)
    prompt = (f"Analise a seguinte tabela de dados:\n{df.head().to_string()}\nGere um resumo dos principais "
              f"padrões encontrados.")
    resposta = gemini_generate(prompt, model="gemini-2.5-flash")
    return resposta

if __name__ == "__main__":
    resposta = gerar_insights_csv("projeto_gemini/docs/Censo_Cursos_2014.csv")
    print("\n=== Resposta do Modelo ===")
    print(resposta)
    salvar_resposta_em_txt(resposta)
