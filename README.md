# Quantum Entanglement-Assisted Telescope Arrays for Long-Baseline Astronomical Observations

An  Python simulation framework developed by **Srikanth** modeling **quantum entanglement-assisted optical telescope arrays** for long-baseline astronomical observations, evaluating complex visibility recovery (\(\vert{}V\vert{}\) and phase) across multi-kilometer baselines and comparing photon collection efficiency against direct optical fiber links.



---

## 📌 Overview

Optical and near-infrared long-baseline interferometry achieves ultra-high angular resolution (\(\theta \sim \lambda / B\)), but scaling baseline lengths \(B\) beyond a few hundred meters using conventional direct optical links is severely bottlenecked by exponential fiber attenuation (\(\eta \propto 10^{-\alpha L / 10}\)).

Using distributed quantum entanglement (following the Gottesman–Jennewein–Croke quantum repeater / non-local interference paradigm), incoming astronomical photons at distant telescope stations interfere locally with shared entangled ancilla states. This removes the need to physically transmit fragile astronomical photons across lossy optical fibers while preserving both visibility amplitude and phase.

This simulation models:
1. **Complex Visibility Recovery (\(\vert{}V\vert{}\) and Phase):** Quantum interference and coincidence measurement statistics across baselines from \(0\text{ m}\) to \(3000\text{ m}\), validating simulated visibility estimates against analytical source models (e.g., an asymmetric binary/multi-component stellar source).
2. **Photon Transmission & Efficiency Scaling:** Comparison of the useful fraction of detected photons as a function of baseline distance (\(0\text{ km}\) to \(100\text{ km}\)) between exponential fiber loss in a direct optical link and a distance-independent ideal entanglement supply.

---

## 📊 Simulation Results

The generated 3-panel plot demonstrates the core physics and scaling advantage of entanglement-assisted telescope arrays:

* **Panel 1 (`|V|` vs. Baseline):** Simulated visibility amplitude (orange markers) closely tracks the analytical ground-truth visibility curve (blue line) across baselines up to \(3000\text{ m}\), oscillating between \(\vert{}V\vert{} \approx 0.33\) and \(1.0\) with a fringe period of \(\sim 1600\text{ m}\).
* **Panel 2 (`Phase (rad)` vs. Baseline):** Simulated interferometric phase measurements accurately recover the true non-zero phase modulation (\(\approx \pm 0.5\text{ rad}\)) induced by source asymmetry across the \(3000\text{ m}\) baseline range.
* **Panel 3 (`Useful fraction of photons` vs. Baseline):** While a direct optical fiber link decays exponentially from \(10^0\) down to \(10^{-1}\) over \(100\text{ km}\) (at \(\sim 0.1\text{ dB/km}\) attenuation), an ideal entanglement supply maintains a constant useful photon fraction of \(0.5\), outperforming direct optical transmission for all baselines beyond **\(\sim 30\text{ km}\)**.

---

## 🛠️ Tech Stack & Dependencies

* **Numerical & Scientific Computing:** `NumPy`, `SciPy` (complex visibility modeling, stochastic photon detection, baseline geometry)
* **Quantum Optics & State Simulation:** `QuTiP` *(optional, for density matrix / POVM modeling)*
* **Visualization:** `Matplotlib` (multi-panel linear and semi-log plotting)

---

## 🚀 Getting Started

### Installation
Clone the repository and install the required Python packages:

```bash
git clone https://github.com<your-username>/Quantum-entanglement-assisted-telescope-arrays-for-long-baseline-astronomical-observations.git
cd Quantum-entanglement-assisted-telescope-arrays-for-long-baseline-astronomical-observations
pip install numpy scipy matplotlib
```

### Usage
Run the main simulation script to compute the visibility curves, phase recovery, and photon efficiency scaling:

```bash
python main.py
```

---

## 📂 Repository Structure

```text
├── assets/                  # Generated simulation figures
├── src/
│   ├── source_visibility.py # Analytical sky brightness and true complex visibility (|V|, phase)
│   ├── quantum_receiver.py  # Entanglement-assisted interference and coincidence statistics
│   └── channel_loss.py      # Fiber attenuation vs. entanglement supply scaling models
├── main.py                  # Main script generating the 3-panel comparison plot
├── requirements.txt         # Python dependencies
└── README.md                # Documentation
```

---

## 📚 Background References

1. Gottesman, D., Jennewein, T., & Croke, S. (2012). *Longer-Baseline Telescopes Using Quantum Repeaters*. Physical Review Letters, 109(7), 070503.
2. Khabiboulline, E. T., Borregaard, J., De Greve, K., & Lukin, M. D. (2019). *Optical Interferometry with Quantum Networks*. Physical Review Letters, 123(7), 070504.
3. Bland-Hawthorn, J., Sellars, M. J., & Bartholomew, J. G. (2021). *Quantum memories and the double-slit experiment: implications for astronomical interferometry*. Journal of the Optical Society of America B, 38(7), A86–A98.

---

## 👤 Author

**Srikanth**  
* Original simulation design, implementation, and results.
* GitHub: [@<your-username>](https://github.com<your-username>)
