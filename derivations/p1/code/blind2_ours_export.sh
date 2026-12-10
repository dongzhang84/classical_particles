#!/bin/sh
# Collect our own results for the round-1 blind comparison (stage 4, docs/charged_bh_motion/verification/verif_plan.md).
# Runs the existing scripts unchanged and concatenates their outputs into blind2_ours.txt.
# Run from derivations/p1/code with the project venv:  sh blind2_ours_export.sh
PY=../../../.venv/bin/python
out=blind2_ours.txt
: > $out
for s in l1_response.py l1_solve.py l1_gauge.py l1_decaying.py ckpt15_l2.py \
         mass_flux_identity.py mass_flux_l0.py ckpt15_l1.py ckpt15_analyse3.py; do
  echo "=================== $s" >> $out
  $PY $s >> $out 2>&1
done
echo "done: $out"
