import hashlib

def criptografar(mensagem):
    SHA256 = hashlib.sha256(mensagem.encode('utf-8')).hexdigest()
    MD5 = hashlib.md5(mensagem.encode('utf-8')).hexdigest()
    return SHA256, MD5

# Abre os arquivos de mensagens e validação
with open("mensagens.txt", "r", encoding="utf-8") as f_msg, \
     open("validacao.txt", "r", encoding="utf-8") as f_val, \
     open("resultado.txt", "w", encoding="utf-8") as f_res:  # arquivo de saída

    # Escreve cabeçalho da tabela
    f_res.write("Mensagem | SHA256 | MD5 | Resultado\n")
    f_res.write("-"*60 + "\n")

    for mensagem, validacao in zip(f_msg, f_val):
        mensagem = mensagem.strip()
        validacao = validacao.strip()

        SHA256_cripto, MD5_cripto = criptografar(mensagem)
        sha256_val, md5_val = validacao.split(" - ")

        # Determina o resultado
        if SHA256_cripto == sha256_val and MD5_cripto == md5_val:
            resultado = "SHA256 e MD5 corretos"
        elif SHA256_cripto == sha256_val:
            resultado = "Somente SHA256 correto"
        elif MD5_cripto == md5_val:
            resultado = "Somente MD5 correto"
        else:
            resultado = "Nenhum dos dois corretos"

        # Escreve linha na tabela
        f_res.write(f"{mensagem} | {SHA256_cripto} | {MD5_cripto} | {resultado}\n")

print("Arquivo 'resultado.txt' gerado com sucesso!")
