def insert(
    kursor,
    tabela,
    argument1,
    argument2,
    argument3,
    argument4,
    argument5,
    argument6=None,
):
    if tabela == "Bilety":
        kursor.execute(
            """
            INSERT INTO Bilety (id_biletu, czy_zeskanowane, imie, nazwisko, id_koncertu, qr)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (argument1, argument2, argument3, argument4, argument5, argument6),
        )
        print(f"dodano {argument1}, {argument2}, {argument3}, {argument4}, {argument5}")
    elif tabela == "Koncerty":
        kursor.execute(
            "INSERT INTO Koncerty(czas,nazwa,zespol,opis,ilosc_biletow) VALUES "
            + "(%s, %s, %s, %s, %s)",
            (argument1, argument2, argument3, argument4, argument5),
        )
        print(f"dodano {argument1}, {argument2}, {argument3}, {argument4}, {argument5}")


def delete(kursor, tabela, usuwane):
    if tabela == "Koncerty":
        kursor.execute(f"DELETE FROM {tabela} WHERE " + "id_koncertu = %s", usuwane)
    elif tabela == "Bilety":
        kursor.execute(f"DELETE FROM {tabela} WHERE" + "id_biletu = %s", usuwane)


def edit(kursor, tabela, kolumna, zedytowane, idelementu):
    if tabela == "Koncerty":
        kursor.execute(
            "UPDATE Koncerty SET " + kolumna + " = %s WHERE id_koncertu = %s",
            (zedytowane, idelementu),
        )
    elif tabela == "Bilety":
        kursor.execute(
            "UPDATE Bilety SET " + kolumna + " = %s WHERE id_biletu = %s",
            (zedytowane, idelementu),
        )


# polaczenie,kursor=postgres()
# polaczenie.commit()
# kursor.close()
# polaczenie.close()
