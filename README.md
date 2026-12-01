# Schránka_Ram

Jednoduchá desktopová aplikace pro dočasné uložení textu v paměti RAM a jeho
zkopírování do systémové schránky. Data se neukládají do souboru; při zavření
aplikace se obsah paměti i systémové schránky vymaže.

## Instalace a spuštění odkudkoli

Vyžaduje Python 3 s dostupným Tkinterem. V kořenové složce projektu aplikaci
nainstalujte:

Linux a macOS:
```bash
python3 -m pip install --user .
```

Windows:
```powershell
py -m pip install --user .
```

Potom ji můžete spustit příkazem `ram-clipboard` z libovolné složky. Pokud
příkaz není rozpoznán, přidejte uživatelskou složku se skripty Pythonu do
`PATH`.

Text napište do pole a zvolte **ULOŽIT**. Tlačítko **VLOŽIT** načte uložený
text z RAM a **VYMAZAT** vymaže text.

