# Qtiba progress log

## Work completed so far

- Created the project data layout under `Qtiba/data/`, with:
  - `data/structures/` for protein structures and `structures_summary.csv`.
  - `data/molecules/` for ChEMBL/DHFR molecule datasets and filtering outputs.
  - `data/docking/` for redocking-validation tables.
- Structures selected:
  - **1J3I** — wild-type *P. falciparum* DHFR-TS structure, co-crystallized with WR99210; resolution 2.33 Å.
  - **1J3J** — C59R/S108N double-mutant DHFR-TS structure, co-crystallized with pyrimethamine; resolution 2.30 Å.
  - **1J3K** — N51I/C59R/S108N/I164L quadruple-mutant DHFR-TS structure, co-crystallized with WR99210; resolution 2.10 Å.
- Molecule files:
  - `molecules.csv` contains **30,064 molecules**. It included whole-parasite data rather than only the intended DHFR-targeted set and **should not be used** for the current workflow.
  - `molecules_dhfr.csv` contains **195 molecules** for DHFR target CHEMBL1939.
  - `molecules_filtered.csv` contains **193 molecules passing** the applied drug-likeness/filtering criteria.
  - `molecules_candidates.csv` contains the candidate subset produced from the filtered DHFR set.
- Docking validation:
  - **v1** (`data/docking/validation.csv`): one best pose per structure. Scores were 1J3I **-9.445 kcal/mol**, 1J3J **-9.353 kcal/mol**, and 1J3K **-9.136 kcal/mol**; RMSDs were **5.170, 4.189, and 5.016 Å**, respectively. The main problem was poor pose reproduction despite favorable docking scores: RMSDs were too high for a convincing redocking validation.
  - **v2** (`data/docking/validation_v2.csv`): five poses per structure using symmetry-aware RMSD and a 22 Å box. Best-pose scores/RMSDs were 1J3I **-9.356 / 3.353 Å**, 1J3J **-9.415 / 2.595 Å**, and 1J3K **-9.140 / 3.331 Å**. However, the reported unaligned symmetry-aware heavy-atom RMSDs remained about **4.345–5.280 Å** across poses, so the RMSD/atom-mapping metric remained problematic. On the positive side, centroid distances were close (**0.138–1.499 Å** for the best poses), all best poses retained the key Asp54 contact, and the top-pose contact patterns were broadly consistent with the crystal contacts. `validation_v3.csv` records the more detailed contact/centroid follow-up.

## Dated activity

### 2026-11-28
- Created `Qtiba/notes/progress_log.md`.
- Recorded the existing `data/structures/`, `data/molecules/`, and `data/docking/` layout; the three structures; molecule dataset counts; and v1/v2 validation results and issues.
- No files other than this progress log were changed.

## 2026-11-28 — candidate docking completed

- Found duplicate docking processes; retained PID 795 (lowest PID) and stopped PID 858. Removed 5 duplicate rows from `data/docking/candidate_scores_partial.csv` after saving `candidate_scores_partial_backup.csv`.
- Completed 194 candidate attempts: 176 successful dockings and 18 failures. The run began at 14:11 and finished at 15:57 (about 106 minutes elapsed). The surviving docking process stopped after recording the failures; no further restart was needed.
- Built `data/docking/candidate_scores.csv` with the requested columns and 176 docked molecules. `data/docking/failed.csv` contains the failure records.
- Spearman correlation between docking score and experimental activity expressed as -log10(molar concentration), with lower (more negative) docking score treated as better:
  - Ki only (n=149): 1J3I **-0.2784**, 1J3J **-0.3763**, 1J3K **-0.3033**.
  - IC50 only (n=27): 1J3I **0.4005**, 1J3J **0.2283**, 1J3K **0.3883**.
- Ranks among 176 successfully docked molecules (rank 1 is the most negative score):
  - pyrimethamine: 1J3I **99**, 1J3J **85**, 1J3K **140**.
  - cycloguanil: 1J3I **40**, 1J3J **59**, 1J3K **141**.
  - WR99210: 1J3I **155**, 1J3J **91**, 1J3K **72**.
  - P218: 1J3I **110**, 1J3J **112**, 1J3K **79**.
