# Domaci 4 – Optimizacija performansi i skaliranje pomocu Dask-a

## 1. Opis projekta

Cilj projekta je identifikovati usko grlo u Python programu, optimizovati njegovo izvrsavanje i skalirati obradu na veci skup podataka pomocu Dask biblioteke.

Kao primjer je izabrana simulirana obrada slike vozila. Slika je predstavljena matricom piksela, a nad svakim pikselom primjenjuje se gamma transformacija:

I_novo = 255 * (I / 255) ** 2.2

Projekat predstavlja demonstraciju numericke obrade slike i optimizacije performansi, a ne sistem za stvarnu detekciju ostecenja vozila.

## 2. Pocetna implementacija i profilisanje

Pocetna funkcija koristi dvije ugnijezdene Python for petlje za obradu svakog piksela pojedinacno.

Testirani skup imao je dimenzije 1000 x 1000, odnosno 1.000.000 piksela.

Profilisanjem pomocu cProfile identifikovana je funkcija `spora_obrada` kao glavno usko grlo. U posljednjem izvrsavanju njeno vrijeme izvrsavanja u profilisanom testu bilo je 0.558 sekundi.

Za mjerenje vremena koriscena je i biblioteka timeit. Prosjecno vrijeme pocetne implementacije u posljednjem mjerenju bilo je 0.546081 sekundi.

## 3. Optimizacija pomocu NumPy i Numba

Ista matematicka operacija implementirana je pomocu NumPy vektorizacije i Numba JIT kompajliranja.

### Rezultati na 1.000.000 piksela

| Metoda | Vrijeme (s) | Ubrzanje |
|---|---:|---:|
| Python | 0.546081 | 1.00x |
| NumPy | 0.030724 | 17.77x |
| Numba | 0.026179 | 20.86x |

Ubrzanje se racuna formulom:

Speedup = vrijeme pocetne funkcije / vrijeme optimizovane funkcije

Obje optimizacije ispunile su zahtjev od najmanje 5 puta ubrzanja.

## 4. Provjera jednakosti rezultata

Za provjeru rezultata koriscena je funkcija `numpy.testing.assert_allclose` sa tolerancijama `rtol=1e-12` i `atol=1e-12`.

Provjereno je da Python, NumPy i Numba daju jednake rezultate. Na velikom skupu provjereni su i rezultati Dask implementacije.

Sve provjere su uspjesno prosle.

## 5. Skaliranje pomocu Dask-a

Za skaliranje je kreirana matrica dimenzija 4000 x 4000, odnosno 16.000.000 piksela.

Velicina ulazne matrice iznosila je priblizno 122.07 MiB.

Dask je matricu podijelio na 16 blokova dimenzija 1000 x 1000. Obrada je izvrsena lokalno u Google Colab okruzenju pomocu threads scheduler-a.

### Rezultati na 16.000.000 piksela

| Metoda | Vrijeme (s) |
|---|---:|
| NumPy | 0.505167 |
| Numba | 0.499340 |
| Dask | 0.441144 |

Dask je u ovom eksperimentu bio:

- 1.15 puta brzi od NumPy-a;
- 1.13 puta brzi od Numba-e.

Ovi rezultati predstavljaju konkretno mjerenje u Google Colab okruzenju. Dask ne mora uvijek biti brzi jer ima dodatni trosak raspodjele zadataka i upravljanja blokovima.

## 6. Graficki prikaz

### Ubrzanje optimizovanih funkcija

[Ubrzanje](ubrzanje.png)

![Grafikon ubrzanja](ubrzanje.png)

### Poredjenje vremena na velikom skupu

[Poredjenje](poredjenje_dask.png)

![Poredjenje vremena izvrsavanja](poredjenje_dask.png)

### Tabelarni rezultati

[Preuzmi rezultate mjerenja](mjerenja.csv)

## 7. Zakljucak

Profilisanjem je identifikovana pocetna Python funkcija sa ugnijezdenim petljama kao usko grlo.

NumPy je ubrzao obradu 17.77 puta, dok je Numba ostvarila ubrzanje od 20.86 puta. Time je ispunjen zahtjev zadatka za najmanje petostrukim ubrzanjem.

Provjerom pomocu assert_allclose potvrdjeno je da optimizovane implementacije daju isti rezultat u okviru zadate numericke tolerancije.

Dask je omogucio obradu 16 puta veceg skupa podataka podijeljenog na 16 blokova. U zavrsnom mjerenju ostvario je bolje vrijeme od NumPy i Numba implementacije na velikom skupu.

Eksperiment pokazuje znacaj profilisanja, optimizacije numerickih operacija i skaliranja obrade velikih podataka.

## 8. Upotrijebljeni alati i komande

Biblioteke:
- NumPy
- Numba
- Dask
- cProfile
- timeit
- Matplotlib
- Pandas

Komande i pozivi:
- pip install -r requirements.txt
- cProfile.Profile()
- timeit.repeat()
- @njit
- da.from_array()
- compute(scheduler="threads")
- np.testing.assert_allclose()
- plt.savefig()

## 9. Pokretanje projekta

Instalacija biblioteka:

```bash
pip install -r requirements.txt
```

Pokretanje:

```bash
python main.py
```
