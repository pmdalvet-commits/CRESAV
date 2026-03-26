def validate_game(file: str, window_title: str) -> bool:
    """
    Valida se o fileofgame no .sav corresponde ao título da janela do jogo.
    """
    with open(file, "r", encoding="utf-8") as f:
        lines = f.readlines()
    for line in lines:
        if line.strip().startswith("fileofgame"):
            _, value = line.split("=")
            value = value.strip().strip('"')
            return value == window_title
    return False
