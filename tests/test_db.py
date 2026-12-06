from unittest.mock import MagicMock, call, patch

from odbieranie_danych import (
    getConcertCount,
    getDataConcerts,
    getDataTickets,
    getIdConcert,
    getTicketCount,
)


def test_getConcertCount():
    kursor = MagicMock()
    kursor.fetchone.return_value = (6,)

    assert getConcertCount(kursor) == 6
    kursor.execute.assert_called_once_with("SELECT COUNT(*) FROM Koncerty")


def test_getTicketCount():
    kursor = MagicMock()
    kursor.fetchone.return_value = (3,)

    assert getTicketCount(kursor, True) == 3
    kursor.execute.assert_called_once_with(
        "SELECT COUNT(*) FROM Bilety WHERE czy_zeskanowane = %s", (True,)
    )


def test_getDataConcerts_calculates_offset():
    kursor = MagicMock()
    kursor.fetchall.return_value = [("Koncert",)]

    result = getDataConcerts(kursor, 3)

    assert result == [("Koncert",)]
    kursor.execute.assert_called_once()
    assert kursor.execute.call_args.args[1] == (5, 10)


def test_getDataTickets_generates_missing_qr():
    kursor = MagicMock()
    kursor.fetchall.return_value = [
        ("Koncert", "Jan", "Nowak", "2027-06-15", "ticket-1", False, None)
    ]

    with patch("odbieranie_danych.gen_base64", return_value="generated-qr"):
        result = getDataTickets(kursor, 1, False)

    assert result[0][6] == "generated-qr"
    assert kursor.execute.call_args_list == [
        call(
            """
        SELECT Koncerty.nazwa, Bilety.imie, Bilety.nazwisko,
             Koncerty.czas, Bilety.id_biletu, Bilety.czy_zeskanowane, Bilety.qr
        FROM Bilety
        JOIN Koncerty ON Bilety.id_koncertu = Koncerty.id_koncertu
        WHERE Bilety.czy_zeskanowane = %s
        ORDER BY Bilety.id_biletu
        LIMIT %s OFFSET %s
        """,
            (False, 5, 0),
        ),
        call("UPDATE Bilety SET qr = %s WHERE id_biletu = %s", (result[0][6], "ticket-1")),
    ]


def test_getIdConcert():
    kursor = MagicMock()
    kursor.fetchone.return_value = (12,)

    assert getIdConcert(kursor) == 12
    kursor.execute.assert_called_once_with(
        "SELECT COALESCE(MAX(id_koncertu), 0) + 1 FROM Koncerty"
    )
