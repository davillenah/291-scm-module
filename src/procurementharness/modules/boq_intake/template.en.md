# Introduction

This document presents the draft bill of quantities of board @@BOARD@@: the cables grouped by specification, the protective devices and the equipment counted by other disciplines. Quantities only, no prices.

# Design data

@@CIRCUITS@@ circuits and @@EQUIPMENT@@ equipment lines are counted, with the data the calculation of each circuit hands over. Cable lengths are increased by @@ALLOWANCE@@ % for wastage, @@ROUND_UP@@.

# General calculation methodology

The cables are grouped by specification (material, insulation, phase conductors and the phase, neutral and protective sections); their quantity is:

$$L = \left( \sum_i L_i \right) \left( 1 + \frac{p}{100} \right)$$

Where:

- $L_i$: length of each circuit of the same specification, the one its calculation used, in m.
- $p$: wastage allowance declared by the project, in %.

One protective device is counted per circuit, grouped by kind, rated current, poles and breaking capacity. The equipment is taken as its discipline counted it. A missing datum is not assumed: it stays an issue of the circuit.

# Calculation

@@TABLE@@

# Results

The bill has @@LINES@@ lines: @@CABLE_M@@ m of cable and @@DEVICES@@ protective devices.

# Conclusions

@@OPEN_MATTERS@@

# References

- Counting method ported from the procurement engine of the EPC-291 platform.
- Circuits and equipment handed over by the calculation disciplines.

# Annexes

## Annex A - Input data

The input data are the board, the wastage allowance, the rounding of lengths, the circuits with their cable, length and protective device, and the equipment lines with their discipline.
