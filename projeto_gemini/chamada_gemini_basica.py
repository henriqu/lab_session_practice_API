from projeto_gemini.clients.gemini_client import gemini_generate

def salvar_resposta_em_txt(resposta: str, caminho_saida: str = "projeto_gemini/respostas/resposta_basica.txt"):
    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write(resposta)
    print(f"\n✅ Resposta salva em: {caminho_saida}")

def chamada_basica():
    prompt = "Explique brevemente o que é teste de software."
    resposta = gemini_generate(prompt, model="gemini-2.5-flash")
    print("Resposta Gemini:\n", resposta)
    return resposta

if __name__ == "__main__":
    resposta = chamada_basica()
    print("\n=== Resposta do Modelo ===")
    print(resposta)
    salvar_resposta_em_txt(resposta)
