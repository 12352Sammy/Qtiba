#!/usr/bin/env python3
"""Resume-safe AutoDock Vina screening of candidate molecules against v2 chain-A receptors."""
import csv, logging, os, sys, traceback
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import AllChem
from meeko import MoleculePreparation, PDBQTWriterLegacy
from vina import Vina

ROOT = Path(__file__).resolve().parents[2]
CANDIDATES = ROOT / "data/molecules/molecules_candidates.csv"
RECEPTORS = ROOT / "data/docking/v2/receptors"
PARTIAL = ROOT / "data/docking/candidate_scores_partial.csv"
FAILED = ROOT / "data/docking/failed.csv"
LOGFILE = ROOT / "data/docking/docking.log"
TARGETS = {
    "1J3I": (28.021, 6.081, 59.787),
    "1J3J": (28.165, 5.311, 58.672),
    "1J3K": (28.856, 6.126, 60.192),
}
BOX_SIZE = (22.0, 22.0, 22.0)
EXHAUSTIVENESS = 16
POSES = 5

logging.basicConfig(filename=LOGFILE, level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")


def existing_ids():
    ids = set()
    if PARTIAL.exists():
        with PARTIAL.open(newline="") as f:
            for row in csv.DictReader(f):
                if row.get("chembl_id"):
                    ids.add(row["chembl_id"])
    return ids


def append_row(path, fieldnames, row):
    new = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerow(row)
        f.flush()
        os.fsync(f.fileno())


def ligand_pdbqt(smiles, name):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError("RDKit could not parse SMILES")
    mol = Chem.AddHs(mol)
    if AllChem.EmbedMolecule(mol, randomSeed=0xC0FFEE) != 0:
        raise ValueError("3-D embedding failed")
    try:
        AllChem.MMFFOptimizeMolecule(mol, maxIters=500)
    except Exception:
        AllChem.UFFOptimizeMolecule(mol, maxIters=500)
    mol.SetProp("_Name", str(name))
    setup = MoleculePreparation()
    setups = setup.prepare(mol)
    return PDBQTWriterLegacy.write_string(setups[0])[0]


def dock_one(smiles, chembl_id):
    ligand = ligand_pdbqt(smiles, chembl_id)
    scores = {}
    for target, center in TARGETS.items():
        v = Vina(sf_name="vina", verbosity=0)
        v.set_receptor(str(RECEPTORS / f"{target}_chainA.pdbqt"))
        v.set_ligand_from_string(ligand)
        v.compute_vina_maps(center=center, box_size=BOX_SIZE)
        v.dock(exhaustiveness=EXHAUSTIVENESS, n_poses=POSES)
        scores[target] = float(v.energies(n_poses=1)[0][0])
    return scores


def main():
    done = existing_ids()
    with CANDIDATES.open(newline="") as f:
        molecules = list(csv.DictReader(f))
    fields = ["chembl_id", "name", "score_1J3I", "score_1J3J", "score_1J3K"]
    fail_fields = ["chembl_id", "name", "activity_type", "activity_value", "units", "stage", "reason"]
    processed = skipped = failures = 0
    logging.info("Started: %d candidates, %d already complete", len(molecules), len(done))
    for mol in molecules:
        cid = mol.get("chembl_id") or mol.get("name")
        if cid in done:
            skipped += 1
            continue
        try:
            scores = dock_one(mol["smiles"], cid)
            append_row(PARTIAL, fields, {"chembl_id": cid, "name": mol.get("name", cid), **{f"score_{t}": scores[t] for t in TARGETS}})
            done.add(cid); processed += 1
        except Exception as exc:
            failures += 1
            append_row(FAILED, fail_fields, {"chembl_id": cid, "name": mol.get("name", cid), "activity_type": mol.get("activity_type", ""), "activity_value": mol.get("activity_value", ""), "units": mol.get("units", ""), "stage": "preparation_or_docking", "reason": f"{type(exc).__name__}: {exc}"})
            logging.exception("FAILED %s", cid)
        if (processed + failures) % 20 == 0:
            logging.info("Progress: %d newly processed (%d successes, %d failures), %d skipped", processed + failures, processed, failures, skipped)
    logging.info("Finished: %d successes, %d failures, %d skipped", processed, failures, skipped)

if __name__ == "__main__":
    try:
        main()
    except Exception:
        logging.exception("Fatal error")
        raise
