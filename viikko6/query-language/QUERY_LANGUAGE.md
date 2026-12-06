# Kyselykieli

Ohjelma osaa muodostaa pelaajasuodattimen sekä `QueryBuilder`-olioilla että kyselymerkkijonosta `parse()`-funktiolla. Molemmissa tapauksissa tuloksena on matcher, jonka voi antaa `Statistics.matches()`-metodille.

## Kielioppi

Kysely koostuu yhdestä tai useammasta ehdosta. Ehtoja voi yhdistää pienillä kirjaimilla kirjoitetuilla operaattoreilla `not`, `and` ja `or`.

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = <joukkue>` | Pelaaja kuuluu annettuun joukkueeseen. | `team = NYR` |
| `<attribuutti> >= <luku>` | Attribuutin arvo on vähintään luku. | `goals >= 10` |
| `<attribuutti> < <luku>` | Attribuutin arvo on lukua pienempi. | `points < 50` |
| `not <ehto>` | Ehto ei täyty. | `not team = NYR` |

Numeerisessa vertailussa käytettävän attribuutin tulee olla `Player`-olion numeerinen attribuutti, esimerkiksi `goals`, `assists` tai laskettu `points`. Joukkue-ehdossa attribuutti on aina `team`. Parseri tunnistaa attribuutit tunnisteina; vertailun onnistuminen edellyttää, että attribuutti on olemassa ja numeerinen. Luvut ovat ei-negatiivisia kokonaislukuja.

Kieliopin rakenne:

```text
query       := conjunction ("or" conjunction)*
conjunction := unary ("and" unary)*
unary       := "not" unary | condition
condition   := "team" "=" identifier
             | numeric_attribute (">=" | "<") integer
numeric_attribute := identifier  # muu kuin "team"
identifier  := [A-Za-z_][A-Za-z0-9_]*
integer     := [0-9]+
```

Sidontajärjestys tiukimmasta löyhimpään on `not`, `and`, `or`. Suluilla ryhmittelyä ei tueta.

```mermaid
flowchart TD
    not["not (tiukin etusija)"] --> and["and"]
    and --> or["or (löyhin etusija)"]
```

## Esimerkkejä

Yksinkertainen kysely:

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

Tämä palauttaa NYR:n pelaajat, joilla on vähintään 10 mutta alle 20 maalia. Esimerkiksi:

```text
Alexis Lafrenière    NYR          17 + 28 = 45
Jonny Brodzinski     NYR          12 + 7  = 19
Adam Fox             NYR          10 + 51 = 61
```

`and` sitoo `or`-operaattoria vahvemmin. Seuraava kysely tarkoittaa: (PHI:ssa pelaava, vähintään 10 syöttöä ja alle 10 maalia) tai (EDM:ssa pelaava, vähintään 50 pistettä).

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

`not` kääntää seuraavan ehdon totuusarvon. Seuraavassa vain NYR:n ulkopuoliset pelaajat, joilla on vähintään 10 maalia, täyttävät kyselyn:

```python
matcher = parse("not team = NYR and goals >= 10")
```

Virheellinen tai tuettuun kielioppiin sopimaton kysely nostaa `ValueError("Invalid query syntax")`-poikkeuksen.

## Toteutuksen rakenne

`index.py` muodostaa `PlayerReader`in ja `Statistics`-olion. `PlayerReader` lukee pelaajatiedoston `Player`-olioiksi, ja `Statistics` säilyttää pelaajalistan. `parse()` jäsentää kyselymerkkijonon ja palauttaa matcher-olion. `Statistics.matches()` kutsuu matcherien `test(player)`-metodia ja palauttaa ehdot täyttävät pelaajat.

```mermaid
flowchart LR
    url["Pelaajatiedoston URL"] --> reader["PlayerReader"]
    reader --> players["Player-oliot"]
    players --> stats["Statistics"]

    text["Kyselymerkkijono"] --> parse["parse() / _Parser"]
    parse --> builder["QueryBuilder"]
    builder --> matcher["Matcher-puu"]
    matcher --> stats
    stats --> result["Täsmäävät pelaajat"]
```

`_Parser` tokenisoi merkkijonon ja jäsentää sen etusijajärjestyksessä: ensin ehdot ja `not`, sitten `and`-ryhmät ja lopuksi `or`-ryhmät. Ehtojen toteutusta ei kopioida parseriin, vaan `QueryBuilder` luo `PlaysIn`-, `HasAtLeast`- ja `HasFewerThan`-matchereita. `and_()`, `one_of()` ja `negate()` yhdistävät rakennettuja kyselyitä; varsinaisen vertailun tekevät `matchers.py`-luokan `test()`-metodit.
