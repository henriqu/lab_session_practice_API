from projeto_openai.clients.gpt_client import gpt_completion

def salvar_resposta_em_txt(resposta: str, caminho_saida: str = "projeto_openai/respostas/resposta_trabalho.txt"):
    """Salva a resposta do modelo em um arquivo TXT."""
    with open(caminho_saida, "w", encoding="utf-8") as f:
        f.write(resposta)
    print(f"\n✅ Resposta salva em: {caminho_saida}")

def extrair_relacoes(texto_informado: str) -> str:
    prompt = f"""
    Sobre o tema informado pelo usuário quais novidades estão disponíveis: {texto_informado} """
    resposta = gpt_completion(prompt, model="gpt-5")
    return resposta

if __name__ == "__main__":
    print("Digite ou cole o conteúdo do seu trabalho acadêmico abaixo (pressione Enter duas "
          "vezes para finalizar):")
    linhas = []
    while True:
        linha = input()
        if linha.strip() == "":
            break
        linhas.append(linha)
    texto_usuario = "\n".join(linhas)

    resultado = extrair_relacoes(texto_usuario)
    print("\n=== Resultado da Extração de Relações ===")
    print(resultado)

salvar_resposta_em_txt(resultado)