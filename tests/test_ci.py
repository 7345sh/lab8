import pytest

from lab8.cli import main


def test_cli_average(monkeypatch, capsys):
    # Имитация аргументов командной строки
    monkeypatch.setattr(
        "sys.argv",
        ["average", "2", "4", "6"]
    )

    main()

    # Проверка вывода программы
    captured = capsys.readouterr()
    assert "4.0" in captured.out


def test_cli_invalid_input(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["average", "abc"]
    )

    # Проверка завершения программы при ошибке ввода
    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2


def test_cli_empty_input(monkeypatch):
    monkeypatch.setattr(
        "sys.argv",
        ["average"]
    )

    with pytest.raises(SystemExit) as error:
        main()

    assert error.value.code == 2
