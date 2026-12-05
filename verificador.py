print("=== VERIFICADOR DE SENHAS ===")

senha = input("Digite uma senha para analisar: ")

tem_maiuscula = any(letra.isupper() for letra in senha)
tem_minuscula = any(letra.islower() for letra in senha)
tem_numero = any(letra.isdigit() for letra in senha)
tem_caractere_especial = any(not letra.isalnum() for letra in senha)

pontuacao = 0

if len(senha) >= 8:
    pontuacao += 1

if tem_maiuscula:
    pontuacao += 1

if tem_minuscula:
    pontuacao += 1

if tem_numero:
    pontuacao += 1

if tem_caractere_especial:
    pontuacao += 1

if pontuacao <= 2:
    classificacao = "FRACA"
elif pontuacao <= 4:
    classificacao = "MEDIA"
else:
    classificacao = "FORTE"

print("\nResultado da análise:")
print("Pontuação:", pontuacao, "de 5")
print("Segurança da senha:", classificacao)