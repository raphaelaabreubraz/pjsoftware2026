def calcular_media(notas):
    if not notas:
        return 0.0
    return sum(notas) / len(notas)


if __name__ == "__main__":
    exemplo = [8.0, 7.5, 9.0]
    print(f"Média: {calcular_media(exemplo):.2f}")