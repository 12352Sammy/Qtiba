# Qtiba

Qtiba is a quantum-assisted tool that screens molecules against resistant forms of malaria DHFR to find ones that keep working against mutations.

## Folder structure

```text
Qtiba/
├── data/
│   ├── docking/       Docking inputs, validation data, scores, and scripts
│   ├── molecules/     Molecule datasets and candidate lists
│   ├── structures/    DHFR structures and structure summaries
│   └── ...
├── notes/             Project progress notes
├── .gitignore         Git exclusions
└── README.md          Project overview
```
## Problem

Malaria kills hundreds of thousands of people every year, mostly children in Africa. The parasite keeps mutating, so medicines that work today can stop working tomorrow. Mutations in the parasite's DHFR protein have already weakened older drugs such as pyrimethamine and cycloguanil. Finding replacement molecules the traditional way takes years and a lot of money.

## Our solution

Qtiba screens each molecule against the normal DHFR protein and two resistant forms (a double mutant and a quadruple mutant). It predicts activity with a quantum-kernel model and ranks molecules by how well they hold up across all the mutations. Results appear in an interactive dashboard where researchers and manufacturers can sort, filter and compare candidates before choosing which to test in the lab.

## How it works

1. **Targets:** three real crystal structures of malaria DHFR-TS: normal (1J3I), double mutant (1J3J) and quadruple mutant (1J3K).
2. **Molecules:** 194 inhibitor-like molecules with measured activity from ChEMBL, cleaned and checked for drug-likeness.
3. **Docking baseline:** each molecule is docked into all three protein versions with AutoDock Vina.
4. **Quantum model:** a 6-qubit quantum kernel (Qiskit, exact simulation on qBraid) predicts activity from docking scores and molecular properties.
5. **Robustness ranking:** a combined score rewards strong binding in every version, a small loss of binding in the mutant, and high predicted activity.
6. **Pipeline and dashboard:** one reusable script screens any new molecule list, and a dashboard lets users reweight the ranking and inspect each molecule.

## Why quantum

Binding between a molecule and a protein is a quantum-mechanical problem, so quantum methods are a natural long-term fit for drug discovery. Qtiba is a quantum-ready pipeline: the quantum model is a drop-in component that can grow to larger circuits and real hardware as devices improve.

## Results so far

- After tuning inside cross-validation, the quantum kernel reached about the same accuracy as classical models (Spearman correlation about 0.38 for the quantum kernel, an RBF model and Ridge regression). We claim comparable performance, not a quantum advantage.
- The robustness ranking agrees only weakly with measured activity (0.27).
- Pyrimethamine and cycloguanil rank low overall, which fits their history. WR99210 and P218, designed to resist mutations, rank higher.
- Docking poses did not reach the usual 2 Å accuracy test, so docking scores are treated as a baseline.

## Limitations and next steps

- The current library is small (194 molecules with known activity). Next, screen a larger antifolate-like library, with a similarity check that flags molecules too different from the training set.
- Add more mutant structures and a better pose-validation step.
- Test the quantum kernel on real hardware for a small subset and compare it with the simulator.
- Validate the top candidates with chemists and, where possible, in lab assays.

Qtiba produces a shortlist for testing, not proven drug candidates.

## Documents

- [Hackathon proposal](https://drive.google.com/file/d/1bJy2bPDwoiAkwLbk8SUHadJc7fRpiHpt/view?usp=drive_link)
- [Pitch deck](https://drive.google.com/file/d/1Q7rrqm7q3t84z3VzyunYpyCJ2mnUIcnP/view?usp=drive_link)

## Tools and data

qBraid Lab, Qiskit, RDKit, AutoDock Vina, ChEMBL and the RCSB Protein Data Bank.

## Team

| Name | GitHub |
| --- | --- |
| Samuel Waweru | [12352Sammy](https://github.com/12352Sammy) |
| Phenny Mwaisaka | [Mwaisaks](https://github.com/Mwaisaks) |
| Job Nyaribari | [Jobcode003](https://github.com/Jobcode003) |
| Joshua Mumo | [mumoh9796](https://github.com/mumoh9796) |
