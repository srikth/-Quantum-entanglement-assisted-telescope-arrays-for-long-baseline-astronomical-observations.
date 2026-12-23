
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(1)
MAS = np.pi / 180 / 3600 / 1000          # milliarcsecond in radians


def p_correlated(theta, delta):
    """Exact two-photon calculation, given one click at each station."""
    h = 1 / np.sqrt(2)
    # output modes: c, d (station A) and e, f (station B)
    star = h * np.array([h, h, h * np.exp(1j * theta), h * np.exp(1j * theta)])
    anc = h * np.array([h, -h, h * np.exp(1j * delta), -h * np.exp(1j * delta)])
    prob = {(i, j): abs(star[i] * anc[j] + anc[i] * star[j])**2
            for i in (0, 1) for j in (2, 3)}
    return (prob[0, 2] + prob[1, 3]) / sum(prob.values())


def measure_visibility(v, photons, fidelity=1.0, settings=8):
    """Monte Carlo: scan the ancilla phase delta and fit the fringe."""
    deltas = np.linspace(0, 2 * np.pi, settings, endpoint=False)
    contrast = []
    for delta in deltas:
        a, phi = abs(v) * fidelity, np.angle(v)
        p = (1 + a) / 2 * p_correlated(phi, delta) \
            + (1 - a) / 2 * p_correlated(phi + np.pi, delta)
        usable = rng.binomial(photons // settings, 0.5)   # post-selection
        k = rng.binomial(usable, np.clip(p, 0, 1))
        contrast.append(2 * k / usable - 1)
    fit = 2 * np.mean(np.array(contrast) * np.exp(1j * deltas))
    return fit / fidelity                                 # calibrated


def binary_visibility(baseline, wavelength, sep_mas, flux_ratio):
    u = baseline / wavelength
    return (1 + flux_ratio * np.exp(-2j * np.pi * u * sep_mas * MAS)) / (1 + flux_ratio)


def main():
    wavelength, sep, ratio = 1550e-9, 0.2, 0.5
    baselines = np.linspace(10, 3000, 30)                 # metres
    truth = binary_visibility(baselines, wavelength, sep, ratio)
    meas = np.array([measure_visibility(v, 40000, fidelity=0.9) for v in truth])
    print(f"RMS error in |V|:   {np.std(np.abs(meas) - np.abs(truth)):.4f}")
    print(f"RMS error in phase: {np.std(np.angle(meas / truth)):.4f} rad")

    seps = np.linspace(0.05, 0.5, 901)
    chi2 = [np.sum(np.abs(meas - binary_visibility(baselines, wavelength, s, ratio))**2)
            for s in seps]
    print(f"Binary separation: true {sep} mas, recovered {seps[np.argmin(chi2)]:.4f} mas")

    # Relative useful-photon rate, fibre loss 0.2 dB/km
    km = np.linspace(0, 100, 200)
    direct = 10**(-0.2 * (km / 2) / 10)                   # combine at midpoint
    assisted = np.full_like(km, 0.5)                      # ideal repeaters/memories

    fig, ax = plt.subplots(1, 3, figsize=(15, 4))
    for a, f, label in ((ax[0], np.abs, "|V|"), (ax[1], np.angle, "Phase (rad)")):
        a.plot(baselines, f(truth), label="true")
        a.plot(baselines, f(meas), "o", ms=4, label="simulated")
        a.set(xlabel="Baseline (m)", ylabel=label)
        a.legend()
    ax[2].semilogy(km, direct, label="direct optical link")
    ax[2].semilogy(km, assisted, label="ideal entanglement supply")
    ax[2].set(xlabel="Baseline (km)", ylabel="Useful fraction of photons")
    ax[2].legend()
    fig.tight_layout()
    fig.savefig("entangled_array_results.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
