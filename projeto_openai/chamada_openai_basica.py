from projeto_openai.clients.gpt_client import gpt_completion

def salvar_resposta_em_txt(resposta: str, caminho_saida: str = "projeto_openai/respostas/resposta_basica.txt"):
    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write(resposta)
    print(f"\n✅ Resposta salva em: {caminho_saida}")

if __name__ == "__main__":
    prompt = "Escreva uma frase curta sobre IA generativa."
    resposta = gpt_completion(prompt)
    print(resposta)
    salvar_resposta_em_txt(resposta)
