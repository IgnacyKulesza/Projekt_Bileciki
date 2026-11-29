from unittest.mock import MagicMock

from odbieranie_danych import getConcertCount


def test_getConcertCount():
    kursor = MagicMock()
    kursor.fetchone.return_value = (6,)
    assert getConcertCount(kursor) == 6
    # testowana funkcja ^^       ^^^ oczekiwany wynik
    # pytest szuka assertów
