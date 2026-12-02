import numpy as np
import timeit
import cProfile
import pstats
import io
import dask.array as da

from numba import njit


GAMMA = 2.2


def spora_obrada(slika):
    visina, sirina = slika.shape
    rezultat = np.zeros((visina, sirina))

    for i in range(visina):
        for j in range(sirina):
            piksel = slika[i, j]
            rezultat[i, j] = 255 * ((piksel / 255) ** GAMMA)

    return rezultat


def numpy_obrada(slika):
    return 255 * np.power(slika / 255, GAMMA)


@njit
def numba_obrada(slika):
    visina, sirina = slika.shape
    rezultat = np.zeros((visina, sirina))

    for i in range(visina):
        for j in range(sirina):
            piksel = slika[i, j]
            rezultat[i, j] = 255 * ((piksel / 255) ** GAMMA)

    return rezultat


def izmjeri_vrijeme(funkcija, ponavljanja=5):
    vremena = timeit.repeat(
        funkcija,
        number=3,
        repeat=ponavljanja
    )
    return np.median(vremena) / 3


def main():
    np.random.seed(42)

    slika = np.random.randint(
        0, 256, size=(1000, 1000)
    ).astype(np.float64)

    profiler = cProfile.Profile()
    profiler.enable()
    rezultat_python = spora_obrada(slika)
    profiler.disable()

    stream = io.StringIO()
    pstats.Stats(
        profiler, stream=stream
    ).sort_stats("cumtime").print_stats(10)

    print("cProfile izvjestaj:")
    print(stream.getvalue())

    rezultat_numpy = numpy_obrada(slika)
    rezultat_numba = numba_obrada(slika)

    np.testing.assert_allclose(
        rezultat_python, rezultat_numpy,
        rtol=1e-12, atol=1e-12
    )

    np.testing.assert_allclose(
        rezultat_python, rezultat_numba,
        rtol=1e-12, atol=1e-12
    )

    vrijeme_python = izmjeri_vrijeme(
        lambda: spora_obrada(slika)
    )
    vrijeme_numpy = izmjeri_vrijeme(
        lambda: numpy_obrada(slika)
    )
    vrijeme_numba = izmjeri_vrijeme(
        lambda: numba_obrada(slika)
    )

    print("\nREZULTATI NA 1 MILION PIKSELA")
    print(f"Python: {vrijeme_python:.6f} s")
    print(f"NumPy:  {vrijeme_numpy:.6f} s")
    print(f"Numba:  {vrijeme_numba:.6f} s")

    print(
        f"NumPy ubrzanje: {vrijeme_python / vrijeme_numpy:.2f}x"
    )
    print(
        f"Numba ubrzanje: {vrijeme_python / vrijeme_numba:.2f}x"
    )

    slika_velika = np.random.randint(
        0, 256, size=(4000, 4000)
    ).astype(np.float64)

    dask_slika = da.from_array(
        slika_velika,
        chunks=(1000, 1000)
    )

    dask_rezultat = 255 * da.power(
        dask_slika / 255, GAMMA
    )

    rezultat_dask = dask_rezultat.compute(
        scheduler="threads"
    )

    rezultat_numpy_veliki = numpy_obrada(slika_velika)
    rezultat_numba_veliki = numba_obrada(slika_velika)

    np.testing.assert_allclose(
        rezultat_numpy_veliki, rezultat_dask,
        rtol=1e-12, atol=1e-12
    )

    np.testing.assert_allclose(
        rezultat_numba_veliki, rezultat_dask,
        rtol=1e-12, atol=1e-12
    )

    vrijeme_numpy_veliki = izmjeri_vrijeme(
        lambda: numpy_obrada(slika_velika)
    )
    vrijeme_numba_veliki = izmjeri_vrijeme(
        lambda: numba_obrada(slika_velika)
    )
    vrijeme_dask = izmjeri_vrijeme(
        lambda: dask_rezultat.compute(scheduler="threads")
    )

    print("\nREZULTATI NA 16 MILIONA PIKSELA")
    print(f"NumPy: {vrijeme_numpy_veliki:.6f} s")
    print(f"Numba: {vrijeme_numba_veliki:.6f} s")
    print(f"Dask:  {vrijeme_dask:.6f} s")

    print(
        f"Dask / NumPy: {vrijeme_numpy_veliki / vrijeme_dask:.2f}x"
    )
    print(
        f"Dask / Numba: {vrijeme_numba_veliki / vrijeme_dask:.2f}x"
    )

    print("\nSve provjere su uspjesno zavrsene.")


if __name__ == "__main__":
    main()
