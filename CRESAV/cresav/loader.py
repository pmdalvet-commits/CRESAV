def load_sav(file: str) -> dict:
    """
    Lê um arquivo .sav da CreamySave e retorna os dados persistentes.
    """
    data = {}
    with open(file, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for line in lines:
        if line.strip().startswith("persistent"):
            # Exemplo: persistent vida = 100
            parts = line.replace("persistent", "").strip().split("=")
            key = parts[0].strip()
            value = eval(parts[1].strip())
            data[key] = value
    return data
