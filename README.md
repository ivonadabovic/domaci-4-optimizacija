
# Domaci 4 – Optimizacija performansi i skaliranje pomocu Dask-a

## 1. Opis projekta

Cilj projekta je identifikovati usko grlo u Python programu, optimizovati njegovo izvrsavanje i skalirati obradu na veci skup podataka pomocu Dask biblioteke.

Kao primjer je izabrana simulirana obrada slike vozila. Slika je predstavljena matricom piksela, a nad svakim pikselom primjenjuje se gamma transformacija:

\[
I_{novo} = 255 \cdot (I / 255)^{2.2}
\]

Projekat predstavlja demonstraciju numericke obrade slike i optimizacije performansi, a ne sistem za stvarnu detekciju ostecenja vozila.

## 2. Pocetna implementacija i profilisanje

Pocetna funkcija koristi dvije ugnijezdene Python for petlje za obradu svakog piksela pojedinacno.

Testirani skup imao je dimenzije 1000 x 1000, odnosno 1.000.000 piksela.

Profilisanjem pomocu `cProfile` identifikovana je funkcija `spora_obrada` kao glavno usko grlo. U profilisanom izvrsavanju njeno vrijeme izvrsavanja bilo je 0.558 sekundi.

Za mjerenje vremena koriscena je i biblioteka `timeit`. Vrijeme pocetne implementacije u zavrsnom mjerenju bilo je 0.546081 sekundi.

## 3. Optimizacija pomocu NumPy i Numba

Ista matematicka operacija implementirana je pomocu NumPy vektorizacije i Numba JIT kompajliranja.

### Rezultati na 1.000.000 piksela

| Metoda | Vrijeme (s) | Ubrzanje |
|---|---:|---:|
| Python | 0.546081 | 1.00x |
| NumPy | 0.030724 | 17.77x |
| Numba | 0.026179 | 20.86x |

Ubrzanje se racuna formulom:

**Speedup = vrijeme pocetne funkcije / vrijeme optimizovane funkcije**

NumPy je ubrzao obradu 17.77 puta, dok je Numba ostvarila ubrzanje od 20.86 puta.

Obje optimizacije ispunile su zahtjev zadatka za najmanje petostrukim ubrzanjem.

## 4. Provjera jednakosti rezultata

Za provjeru rezultata koriscena je funkcija `numpy.testing.assert_allclose` sa tolerancijama `rtol=1e-12` i `atol=1e-12`.

Provjereno je da Python, NumPy i Numba daju jednake rezultate u okviru zadate numericke tolerancije. Na velikom skupu provjereni su i rezultati Dask implementacije.

Sve provjere su uspjesno prosle.

## 5. Skaliranje pomocu Dask-a

Za skaliranje je kreirana matrica dimenzija 4000 x 4000, odnosno 16.000.000 piksela.

Velicina ulazne matrice iznosila je priblizno 122.07 MiB.

Dask je matricu podijelio na 16 blokova dimenzija 1000 x 1000. Obrada je izvrsena lokalno u Google Colab okruzenju pomocu `threads` scheduler-a.

### Rezultati na 16.000.000 piksela

| Metoda | Vrijeme (s) |
|---|---:|
| NumPy | 0.505167 |
| Numba | 0.499340 |
| Dask | 0.441144 |

### Poredjenje ubrzanja

| Poredjenje | Ubrzanje |
|---|---:|
| Dask / NumPy | 1.15x |
| Dask / Numba | 1.13x |

Dask je u ovom eksperimentu ostvario krace vrijeme izvrsavanja u odnosu na NumPy i Numba implementaciju na velikom skupu podataka.

Ovi rezultati predstavljaju konkretno mjerenje u Google Colab okruzenju. Dask ne mora uvijek biti brzi jer ima dodatni trosak raspodjele zadataka i upravljanja blokovima.

## 6. Graficki prikaz rezultata

### Ubrzanje optimizovanih funkcija

![Grafikon ubrzanja](ubrzanje.png)

### Poredjenje vremena izvrsavanja na velikom skupu

![Poredjenje vremena izvrsavanja](poredjenje_dask.png)

### Tabelarni rezultati

[Preuzmi rezultate mjerenja](mjerenja.csv)

## 7. Zakljucak

Profilisanjem je identifikovana pocetna Python funkcija sa ugnijezdenim petljama kao usko grlo.

NumPy je ubrzao obradu 17.77 puta, dok je Numba ostvarila ubrzanje od 20.86 puta. Time je ispunjen zahtjev zadatka za najmanje petostrukim ubrzanjem.

Provjerom pomocu `assert_allclose` potvrdjeno je da optimizovane implementacije daju isti rezultat u okviru zadate numericke tolerancije.

Dask je omogucio obradu 16 puta veceg skupa podataka podijeljenog na 16 blokova. U zavrsnom mjerenju ostvario je bolje vrijeme izvrsavanja od NumPy i Numba implementacije na velikom skupu.

Vazno je napomenuti da je Dask testiran koriscenjem lokalnog `threads` scheduler-a u Google Colab okruzenju, a ne na distribuiranom klasteru. Rezultati zato predstavljaju lokalno paralelno izvrsavanje i skaliranje obrade podataka.

Eksperiment pokazuje znacaj profilisanja, optimizacije numerickih operacija i skaliranja obrade velikih podataka.

## 8. Upotrijebljeni alati i komande

### Biblioteke

- NumPy
- Numba
- Dask
- cProfile
- timeit
- Matplotlib
- Pandas

### Komande i pozivi

- `pip install -r requirements.txt`
- `cProfile.Profile()`
- `timeit.repeat()`
- `@njit`
- `da.from_array()`
- `compute(scheduler="threads")`
- `np.testing.assert_allclose()`
- `plt.savefig()`

## 9. Dokumentovanje rada sa AI

Tokom izrade domaceg zadatka koriscen je ChatGPT kao pomocni alat za razumijevanje koncepata, planiranje implementacije, provjeru koda i dokumentovanje rezultata.

AI je koriscen za:

- Razumijevanje profilisanja i identifikaciju potencijalnog uskog grla.
- Objasnjenje i poredjenje Python, NumPy i Numba implementacija.
- Pomoc pri implementaciji Dask obrade pomocu blokova.
- Objasnjenje mjerenja vremena i izracunavanje ubrzanja.
- Provjeru ispravnosti rezultata i koriscenja `assert_allclose`.
- Strukturiranje README dokumentacije i prikazivanje rezultata.

### Primjeri upita koriscenih tokom rada

Sljedeci upiti predstavljaju sazetak zahtjeva upucenih AI alatu tokom izrade projekta:

1. Kako da profilisem Python funkciju pomocu cProfile i identifikujem usko grlo?
2. Kako da optimizujem obradu matrice piksela koristeci NumPy vektorizaciju i Numba JIT?
3. Kako da izmjerim vrijeme izvrsavanja pomocu timeit i izracunam ubrzanje u odnosu na pocetnu implementaciju?
4. Kako da primijenim Dask na vecu matricu i podijelim je na manje blokove?
5. Kako da provjerim da li optimizovane implementacije daju iste rezultate kao pocetna funkcija?
6. Kako da prikazem rezultate mjerenja tabelarno i graficki?

AI je koriscen kao pomoc u razvoju i razumijevanju rjesenja. Kod je izvrsavan i testiran u Google Colab okruzenju, a prikazana vremena predstavljaju rezultate stvarnih mjerenja.

## 10. Pokretanje projekta

### Instalacija biblioteka

```bash
pip install -r requirements.txt
```

### Pokretanje

```bash
python main.py
```
