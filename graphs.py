# -*- coding: utf-8 -*-
"""
Created on Sat Dec 12 15:15:15 2026

@author: yarob
"""

import numpy as np
import matplotlib.pyplot as plt
import Time_test_dead_end_filling as ttdef

from A_star import time_astar     
from matplotlib.ticker import ScalarFormatter, NullFormatter

SIZES = (21, 51, 101, 201, 401, 801, 1201)   # alleen oneven getallen, minstens 7
REPEATS = 10


def r_kwadraat(y, y_fit):
    """Hoe goed de lijn past. 1 is perfect."""
    ss_res = np.sum((y - y_fit) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    return 1 - ss_res / ss_tot


def leesbaar(seconden):
    """Zet seconden om in een makkelijkere eenheid."""
    if seconden < 60:
        return f"{seconden:.1f} seconden"
    if seconden < 3600:
        return f"{seconden / 60:.1f} minuten"
    if seconden < 86400:
        return f"{seconden / 3600:.1f} uur"
    if seconden < 86400 * 365:
        return f"{seconden / 86400:.1f} dagen"
    return f"{seconden / (86400 * 365):.1f} jaar"

def nette_assen(ax, sizes, x_log=True):
    """ zet gewone getallen in plaats van 10^x, geen overlappende labels."""
    if x_log:
        ax.set_xticks(sizes)
        ax.set_xticklabels([str(int(s)) for s in sizes])
        ax.xaxis.set_minor_formatter(NullFormatter())
    ax.yaxis.set_major_formatter(ScalarFormatter())
    ax.yaxis.set_minor_formatter(NullFormatter())


if __name__ == "__main__":
    size_maze_n,t_averaged,t_std,success_rate = ttdef.performance_test_2(name="dead_end_filling", #name of the used strategy
       n_th_maze_size=SIZES,   #measuring up to and including the maze size of N
       loop_probability=0,    #probability of loops
        number_of_measurements=10,  #how many measurement per n-sized maze
        max_workers=4   #ammount of cpu cores that is allowed to be used
    )
    # (b) meten
    resultaten = time_astar(sizes=SIZES, repeats=REPEATS)
    sizes = np.array([r[0] for r in resultaten], dtype=float)
    tijden = np.array([r[1] for r in resultaten])       # seconden
    tijden_ms = tijden * 1000

    # (c) gewone plot
    plt.figure()
    plt.plot(sizes, tijden_ms, "o-",label='A_star')
    plt.xlabel("Maze size n (cells per side)")
    plt.plot(SIZES, t_averaged, "r-", label = 'dead_end')
    plt.legend()
    plt.ylabel("Average time (ms)")
    plt.title("A* execution time vs maze size")
    plt.grid(True)

    # (d) machtswet: log t = c * log n + log a
    c, log_a = np.polyfit(np.log(sizes), np.log(tijden), 1)
    fit_ms = np.exp(log_a) * sizes ** c * 1000
    r2_macht = r_kwadraat(np.log(tijden), c * np.log(sizes) + log_a)

    plt.figure()
    plt.loglog(sizes, tijden_ms, "o", label="measured")
    plt.loglog(sizes, fit_ms, "-", label=f"fit: t ~ n^{c:.2f}")
    plt.loglog(SIZES, t_averaged, "r-", label = 'dead_end')
    plt.legend()
    plt.xlabel("Maze size n (cells per side)")
    plt.ylabel("Average time (ms)")
    plt.title("Log-log plot")
    plt.legend()
    plt.grid(True, which="both")
    plt.grid(True, which="both")
    nette_assen(plt.gca(), sizes)

    # (d) exponentieel: log t = k * n + log b
    k, log_b = np.polyfit(sizes, np.log(tijden), 1)
    r2_exp = r_kwadraat(np.log(tijden), k * sizes + log_b)

    plt.figure()
    plt.semilogy(sizes, tijden_ms, "o-")
    plt.semilogy(SIZES, t_averaged, "r-", label = 'dead_end')
    plt.legend()
    plt.xlabel("Maze size n (cells per side)")
    plt.ylabel("Average time (ms, log scale)")
    plt.title("Semi-log plot")
    plt.grid(True, which="both")

    print()
    print(f"Machtswet:     t ~ n^c met c = {c:.3f}   (R^2 = {r2_macht:.4f})")
    print(f"Exponentieel:  t ~ e^(k*n) met k = {k:.5f} (R^2 = {r2_exp:.4f})")

    # (e) extrapolatie naar n = 1.000.000
    n_groot = 1_000_000
    t_groot = np.exp(log_a) * n_groot ** c
    cellen = n_groot ** 2
    print()
    print(f"Geschatte tijd voor n = {n_groot:,}: {leesbaar(t_groot)}")


    plt.show()