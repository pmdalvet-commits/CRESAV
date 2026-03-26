def save_sav(file: str, data: dict, game_name: str):
    """
    Salva os dados persistentes em formato CreamySave.
    """
    with open(file, "w", encoding="utf-8") as f:
        f.write("// CreamySave Save File\n")
        f.write("program SaveSlot1 {\n\n")
        for key, value in data.items():
            f.write(f"    persistent {key} = {repr(value)}\n")
        f.write("\n    save \"" + file + "\"\n")
        f.write("}\n\n")
        f.write(f"fileofgame = \"{game_name}\"\n")
