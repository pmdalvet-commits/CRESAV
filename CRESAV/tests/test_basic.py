import cresav

def test_load_and_save():
    data = {"nivel": 5, "vida": 80, "inventario": ["espada", "poção"]}
    cresav.save_sav("slot_test.sav", data, "Aventura Épica")
    loaded = cresav.load_sav("slot_test.sav")
    assert loaded["vida"] == 80
    assert cresav.validate_game("slot_test.sav", "Aventura Épica")
