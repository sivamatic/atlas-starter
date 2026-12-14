---
id: close-field-manual
title: Controller's month-end field manual
kind: training
owner: accounts-payable
version: '2.1'
effective: '2026-11-01'
status: current
supersedes: ''
acl: finance
render:
- pdf
- docx
defects:
- D-011
---
## Accrual and settlement control samples
The controller first determines whether an invoice posted, then reconciles its journal by currency and sign. A second journal can clear payables when the payment settles. It is not a second purchase. An invoice on hold has no posted liability in this replica and requires separate assessment of the underlying receipt at cutoff. The following extracts are independent close workpapers, not a consolidated trial balance.

## NW-IV-00120 | CC-24 | EUR
Tern Filtration Works, Mill Service. Cutoff trace from NW-PO-00120; original invoice date 2026-11-22.

| Measure | Document currency |
|---|---|
| Invoice net | 953.59 |
| Tax | 71.52 |
| Gross | 1,025.11 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00120 | 2026-11-22 | stock-clearing | 953.59 |
| INV-J-00120 | 2026-11-22 | trade-payables | -1,025.11 |
| INV-J-00120 | 2026-11-22 | input-tax | 71.52 |

Journal balance for the 3 lines attributable to NW-IV-00120: EUR 0.00. No settlement journal for this scheduled EUR payable.

## NW-IV-00251 | CC-11 | EUR
Umber Fluid Works, North Depot. Cutoff trace from NW-PO-00251; original invoice date 2026-11-22.

| Measure | Document currency |
|---|---|
| Invoice net | 6,977.24 |
| Tax | 523.29 |
| Gross | 7,500.53 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00251 | 2026-11-22 | stock-clearing | 6,977.24 |
| INV-J-00251 | 2026-11-22 | trade-payables | -7,500.53 |
| INV-J-00251 | 2026-11-22 | input-tax | 523.29 |

Journal balance for the 3 lines attributable to NW-IV-00251: EUR 0.00. No settlement journal for this scheduled EUR payable.

## NW-IV-00109 | CC-13 | EUR
Slate Fastener Works, East Foundry. Cutoff trace from NW-PO-00109; original invoice date 2026-11-21.

| Measure | Document currency |
|---|---|
| Invoice net | 8,961.52 |
| Tax | 672.11 |
| Gross | 9,633.63 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00109-1 | stud kit | 18 | BIN-15 |
| GR-00109-2 | lock ring | 30 | BIN-15 |

Unposted MATCH-FAIL exposure: EUR 9,633.63. No journal was found for NW-IV-00109; review the receipt before proposing any accrual.

## NW-IV-00240 | CC-24 | USD
Slate Filtration Works, Mill Service. Cutoff trace from NW-PO-00240; original invoice date 2026-11-21.

| Measure | Document currency |
|---|---|
| Invoice net | 1,127.44 |
| Tax | 0.00 |
| Gross | 1,127.44 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00240-1 | filter bowl | 72 | BIN-13 |
| GR-00240-2 | seal cartridge | 83 | BIN-13 |

Unposted MATCH-FAIL exposure: USD 1,127.44. No journal was found for NW-IV-00240; review the receipt before proposing any accrual.

## NW-IV-00098 | CC-02 | EUR
Reed Castings Works, River Assembly. Cutoff trace from NW-PO-00098; original invoice date 2026-11-20.

| Measure | Document currency |
|---|---|
| Invoice net | 51,044.96 |
| Tax | 3,828.37 |
| Gross | 54,873.33 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00098 | 2026-11-20 | stock-clearing | 51,044.96 |
| INV-J-00098 | 2026-11-20 | trade-payables | -54,873.33 |
| INV-J-00098 | 2026-11-20 | input-tax | 3,828.37 |

Journal balance for the 3 lines attributable to NW-IV-00098: EUR 0.00. No settlement journal for this scheduled EUR payable.

## NW-IV-00229 | CC-13 | USD
Reed Fastener Works, East Foundry. Cutoff trace from NW-PO-00229; original invoice date 2026-11-20.

| Measure | Document currency |
|---|---|
| Invoice net | 20,149.27 |
| Tax | 0.00 |
| Gross | 20,149.27 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00229 | 2026-11-20 | stock-clearing | 20,149.27 |
| INV-J-00229 | 2026-11-20 | trade-payables | -20,149.27 |

Journal balance for the 2 lines attributable to NW-IV-00229: USD 0.00. No settlement journal for this scheduled USD payable.

## NW-IV-00087 | CC-15 | USD
Pine Drive Works, North Depot. Cutoff trace from NW-PO-00087; original invoice date 2026-11-19.

| Measure | Document currency |
|---|---|
| Invoice net | 8,145.08 |
| Tax | 0.00 |
| Gross | 8,145.08 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00087 | 2026-11-19 | stock-clearing | 8,145.08 |
| INV-J-00087 | 2026-11-19 | trade-payables | -8,145.08 |

Journal balance for the 2 lines attributable to NW-IV-00087: USD 0.00. No settlement journal for this scheduled USD payable.

## NW-IV-00218 | CC-02 | USD
Quartz Castings Works, River Assembly. Cutoff trace from NW-PO-00218; original invoice date 2026-11-19.

| Measure | Document currency |
|---|---|
| Invoice net | 7,397.93 |
| Tax | 0.00 |
| Gross | 7,397.93 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00218 | 2026-11-19 | stock-clearing | 7,397.93 |
| INV-J-00218 | 2026-11-19 | trade-payables | -7,397.93 |

Journal balance for the 2 lines attributable to NW-IV-00218: USD 0.00. No settlement journal for this scheduled USD payable.

## NW-IV-00349 | CC-13 | CAD
Quartz Fastener Works, East Foundry. Cutoff trace from NW-PO-00349; original invoice date 2026-11-19.

| Measure | Document currency |
|---|---|
| Invoice net | 31,718.26 |
| Tax | 1,585.91 |
| Gross | 33,304.17 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00349 | 2026-11-19 | stock-clearing | 31,718.26 |
| INV-J-00349 | 2026-11-19 | trade-payables | -33,304.17 |
| INV-J-00349 | 2026-11-19 | input-tax | 1,585.91 |

Journal balance for the 3 lines attributable to NW-IV-00349: CAD 0.00. No settlement journal for this scheduled CAD payable.

## NW-IV-00076 | CC-04 | USD
Ochre Controls Works, Mill Service. Cutoff trace from NW-PO-00076; original invoice date 2026-11-18.

| Measure | Document currency |
|---|---|
| Invoice net | 4,282.89 |
| Tax | 0.00 |
| Gross | 4,282.89 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00076 | 2026-11-18 | stock-clearing | 4,282.89 |
| INV-J-00076 | 2026-11-18 | trade-payables | -4,282.89 |

Journal balance for the 2 lines attributable to NW-IV-00076: USD 0.00. No settlement journal for this scheduled USD payable.

## NW-IV-00207 | CC-15 | CAD
Ochre Drive Works, North Depot. Cutoff trace from NW-PO-00207; original invoice date 2026-11-18.

| Measure | Document currency |
|---|---|
| Invoice net | 6,190.19 |
| Tax | 309.51 |
| Gross | 6,499.70 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00207 | 2026-11-18 | stock-clearing | 6,190.19 |
| INV-J-00207 | 2026-11-18 | trade-payables | -6,499.70 |
| INV-J-00207 | 2026-11-18 | input-tax | 309.51 |

Journal balance for the 3 lines attributable to NW-IV-00207: CAD 0.00. No settlement journal for this scheduled CAD payable.

## NW-IV-00338 | CC-02 | CAD
Pine Castings Works, River Assembly. Cutoff trace from NW-PO-00338; original invoice date 2026-11-18.

| Measure | Document currency |
|---|---|
| Invoice net | 1,801.34 |
| Tax | 90.07 |
| Gross | 1,891.41 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00338 | 2026-11-18 | stock-clearing | 1,801.34 |
| INV-J-00338 | 2026-11-18 | trade-payables | -1,891.41 |
| INV-J-00338 | 2026-11-18 | input-tax | 90.07 |

Journal balance for the 3 lines attributable to NW-IV-00338: CAD 0.00. No settlement journal for this scheduled CAD payable.

## NW-IV-00065 | CC-17 | USD
Mica Motion Works, East Foundry. Cutoff trace from NW-PO-00065; original invoice date 2026-11-17.

| Measure | Document currency |
|---|---|
| Invoice net | 12,746.27 |
| Tax | 0.00 |
| Gross | 12,746.27 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00065-1 | bearing cage | 35 | QA-HOLD |
| GR-00065-2 | thrust washer | 46 | BIN-09 |

Unposted MATCH-FAIL exposure: USD 12,746.27. No journal was found for NW-IV-00065; review the receipt before proposing any accrual.

## NW-IV-00196 | CC-04 | CAD
Mica Controls Works, Mill Service. Cutoff trace from NW-PO-00196; original invoice date 2026-11-17.

| Measure | Document currency |
|---|---|
| Invoice net | 170,266.80 |
| Tax | 8,513.34 |
| Gross | 178,780.14 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00196-1 | relay board | 351 | BIN-07 |
| GR-00196-2 | terminal strip | 396 | BIN-07 |

Unposted MATCH-FAIL exposure: CAD 178,780.14. No journal was found for NW-IV-00196; review the receipt before proposing any accrual.

## NW-IV-00327 | CC-15 | GBP
Mica Drive Works, North Depot. Cutoff trace from NW-PO-00327; original invoice date 2026-11-17.

| Measure | Document currency |
|---|---|
| Invoice net | 4,078.58 |
| Tax | 815.72 |
| Gross | 4,894.30 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00327-1 | coupling hub | 33 | BIN-05 |
| GR-00327-2 | shim pack | 44 | BIN-05 |

Unposted MATCH-FAIL exposure: GBP 4,894.30. No journal was found for NW-IV-00327; review the receipt before proposing any accrual.

## NW-IV-00054 | CC-06 | CAD
Juniper Packing Works, River Assembly. Cutoff trace from NW-PO-00054; original invoice date 2026-11-16.

| Measure | Document currency |
|---|---|
| Invoice net | 12,793.77 |
| Tax | 639.69 |
| Gross | 13,433.46 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00054 | 2026-11-16 | stock-clearing | 12,793.77 |
| INV-J-00054 | 2026-11-16 | trade-payables | -13,433.46 |
| INV-J-00054 | 2026-11-16 | input-tax | 639.69 |

Journal balance for the 3 lines attributable to NW-IV-00054: CAD 0.00. No settlement journal for this scheduled CAD payable.

## NW-IV-00185 | CC-17 | CAD
Linden Motion Works, East Foundry. Cutoff trace from NW-PO-00185; original invoice date 2026-11-16.

| Measure | Document currency |
|---|---|
| Invoice net | 5,275.82 |
| Tax | 263.79 |
| Gross | 5,539.61 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00185 | 2026-11-16 | stock-clearing | 5,275.82 |
| INV-J-00185 | 2026-11-16 | trade-payables | -5,539.61 |
| INV-J-00185 | 2026-11-16 | input-tax | 263.79 |

Journal balance for the 3 lines attributable to NW-IV-00185: CAD 0.00. No settlement journal for this scheduled CAD payable.

## NW-IV-00316 | CC-04 | GBP
Linden Controls Works, Mill Service. Cutoff trace from NW-PO-00316; original invoice date 2026-11-16.

| Measure | Document currency |
|---|---|
| Invoice net | 31,979.43 |
| Tax | 6,395.89 |
| Gross | 38,375.32 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00316 | 2026-11-16 | stock-clearing | 31,979.43 |
| INV-J-00316 | 2026-11-16 | trade-payables | -38,375.32 |
| INV-J-00316 | 2026-11-16 | input-tax | 6,395.89 |

Journal balance for the 3 lines attributable to NW-IV-00316: GBP 0.00. No settlement journal for this scheduled GBP payable.

## NW-IV-00043 | CC-19 | CAD
Harbor Fluid Works, North Depot. Cutoff trace from NW-PO-00043; original invoice date 2026-11-15.

| Measure | Document currency |
|---|---|
| Invoice net | 4,425.39 |
| Tax | 221.27 |
| Gross | 4,646.66 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00043 | 2026-11-15 | stock-clearing | 4,425.39 |
| INV-J-00043 | 2026-11-15 | trade-payables | -4,646.66 |
| INV-J-00043 | 2026-11-15 | input-tax | 221.27 |

Journal balance for the 3 lines attributable to NW-IV-00043: CAD 0.00. No settlement journal for this scheduled CAD payable.

## NW-IV-00174 | CC-06 | GBP
Harbor Packing Works, River Assembly. Cutoff trace from NW-PO-00174; original invoice date 2026-11-15.

| Measure | Document currency |
|---|---|
| Invoice net | 8,731.74 |
| Tax | 1,746.35 |
| Gross | 10,478.09 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00174 | 2026-11-15 | stock-clearing | 8,731.74 |
| INV-J-00174 | 2026-11-15 | trade-payables | -10,478.09 |
| INV-J-00174 | 2026-11-15 | input-tax | 1,746.35 |

Journal balance for the 3 lines attributable to NW-IV-00174: GBP 0.00. No settlement journal for this scheduled GBP payable.

## NW-IV-00305 | CC-17 | GBP
Juniper Motion Works, East Foundry. Cutoff trace from NW-PO-00305; original invoice date 2026-11-15.

| Measure | Document currency |
|---|---|
| Invoice net | 32,599.73 |
| Tax | 6,519.95 |
| Gross | 39,119.68 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00305 | 2026-11-15 | stock-clearing | 32,599.73 |
| INV-J-00305 | 2026-11-15 | trade-payables | -39,119.68 |
| INV-J-00305 | 2026-11-15 | input-tax | 6,519.95 |

Journal balance for the 3 lines attributable to NW-IV-00305: GBP 0.00. No settlement journal for this scheduled GBP payable.

## NW-IV-00032 | CC-08 | GBP
Fir Filtration Works, Mill Service. Cutoff trace from NW-PO-00032; original invoice date 2026-11-14.

| Measure | Document currency |
|---|---|
| Invoice net | 10,188.50 |
| Tax | 2,037.70 |
| Gross | 12,226.20 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00032 | 2026-11-14 | stock-clearing | 10,188.50 |
| INV-J-00032 | 2026-11-14 | trade-payables | -12,226.20 |
| INV-J-00032 | 2026-11-14 | input-tax | 2,037.70 |

Journal balance for the 3 lines attributable to NW-IV-00032: GBP 0.00. No settlement journal for this scheduled GBP payable.

## NW-IV-00163 | CC-19 | GBP
Garnet Fluid Works, North Depot. Cutoff trace from NW-PO-00163; original invoice date 2026-11-14.

| Measure | Document currency |
|---|---|
| Invoice net | 3,771.78 |
| Tax | 754.36 |
| Gross | 4,526.14 |
| Posting state | paid |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00163 | 2026-11-14 | stock-clearing | 3,771.78 |
| INV-J-00163 | 2026-11-14 | trade-payables | -4,526.14 |
| INV-J-00163 | 2026-11-14 | input-tax | 754.36 |
| PAY-J-00163 | 2026-11-29 | trade-payables | 4,526.14 |
| PAY-J-00163 | 2026-11-29 | cash-clearing | -4,526.14 |

Journal balance for the 5 lines attributable to NW-IV-00163: GBP 0.00. Settlement evidence: PAY-00163 on 2026-11-29.

## NW-IV-00294 | CC-06 | EUR
Garnet Packing Works, River Assembly. Cutoff trace from NW-PO-00294; original invoice date 2026-11-14.

| Measure | Document currency |
|---|---|
| Invoice net | 17,745.72 |
| Tax | 1,330.93 |
| Gross | 19,076.65 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00294 | 2026-11-14 | stock-clearing | 17,745.72 |
| INV-J-00294 | 2026-11-14 | trade-payables | -19,076.65 |
| INV-J-00294 | 2026-11-14 | input-tax | 1,330.93 |

Journal balance for the 3 lines attributable to NW-IV-00294: EUR 0.00. No settlement journal for this scheduled EUR payable.

## NW-IV-00021 | CC-21 | GBP
Elm Fastener Works, East Foundry. Cutoff trace from NW-PO-00021; original invoice date 2026-11-13.

| Measure | Document currency |
|---|---|
| Invoice net | 60,804.28 |
| Tax | 12,160.86 |
| Gross | 72,965.14 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00021-1 | stud kit | 204 | BIN-03 |
| GR-00021-2 | lock ring | 248 | BIN-03 |

Unposted MATCH-FAIL exposure: GBP 72,965.14. No journal was found for NW-IV-00021; review the receipt before proposing any accrual.

## NW-IV-00152 | CC-08 | EUR
Elm Filtration Works, Mill Service. Cutoff trace from NW-PO-00152; original invoice date 2026-11-13.

| Measure | Document currency |
|---|---|
| Invoice net | 22,394.51 |
| Tax | 1,679.59 |
| Gross | 24,074.10 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00152-1 | filter bowl | 104 | QA-HOLD |
| GR-00152-2 | seal cartridge | 7 | BIN-01 |

Unposted MATCH-FAIL exposure: EUR 24,074.10. No journal was found for NW-IV-00152; review the receipt before proposing any accrual.

## NW-IV-00283 | CC-19 | EUR
Fir Fluid Works, North Depot. Cutoff trace from NW-PO-00283; original invoice date 2026-11-13.

| Measure | Document currency |
|---|---|
| Invoice net | 2,884.89 |
| Tax | 216.37 |
| Gross | 3,101.26 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00283-1 | valve bonnet | 48 | BIN-18 |
| GR-00283-2 | PTFE seat | 60 | BIN-18 |

Unposted MATCH-FAIL exposure: EUR 3,101.26. No journal was found for NW-IV-00283; review the receipt before proposing any accrual.

## NW-IV-00010 | CC-10 | GBP
Cobalt Castings Works, River Assembly. Cutoff trace from NW-PO-00010; original invoice date 2026-11-12.

| Measure | Document currency |
|---|---|
| Invoice net | 11,194.94 |
| Tax | 2,238.99 |
| Gross | 13,433.93 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00010 | 2026-11-12 | stock-clearing | 11,194.94 |
| INV-J-00010 | 2026-11-12 | trade-payables | -13,433.93 |
| INV-J-00010 | 2026-11-12 | input-tax | 2,238.99 |

Journal balance for the 3 lines attributable to NW-IV-00010: GBP 0.00. No settlement journal for this scheduled GBP payable.

## NW-IV-00141 | CC-21 | EUR
Cobalt Fastener Works, East Foundry. Cutoff trace from NW-PO-00141; original invoice date 2026-11-12.

| Measure | Document currency |
|---|---|
| Invoice net | 8,730.49 |
| Tax | 654.79 |
| Gross | 9,385.28 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00141 | 2026-11-12 | stock-clearing | 8,730.49 |
| INV-J-00141 | 2026-11-12 | trade-payables | -9,385.28 |
| INV-J-00141 | 2026-11-12 | input-tax | 654.79 |

Journal balance for the 3 lines attributable to NW-IV-00141: EUR 0.00. No settlement journal for this scheduled EUR payable.

## NW-IV-00272 | CC-08 | USD
Cobalt Filtration Works, Mill Service. Cutoff trace from NW-PO-00272; original invoice date 2026-11-12.

| Measure | Document currency |
|---|---|
| Invoice net | 34,981.76 |
| Tax | 0.00 |
| Gross | 34,981.76 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00272 | 2026-11-12 | stock-clearing | 34,981.76 |
| INV-J-00272 | 2026-11-12 | trade-payables | -34,981.76 |

Journal balance for the 2 lines attributable to NW-IV-00272: USD 0.00. No settlement journal for this scheduled USD payable.

## NW-IV-00130 | CC-10 | EUR
Alder Castings Works, River Assembly. Cutoff trace from NW-PO-00130; original invoice date 2026-11-11.

| Measure | Document currency |
|---|---|
| Invoice net | 8,434.19 |
| Tax | 632.56 |
| Gross | 9,066.75 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00130 | 2026-11-11 | stock-clearing | 8,434.19 |
| INV-J-00130 | 2026-11-11 | trade-payables | -9,066.75 |
| INV-J-00130 | 2026-11-11 | input-tax | 632.56 |

Journal balance for the 3 lines attributable to NW-IV-00130: EUR 0.00. No settlement journal for this scheduled EUR payable.

## NW-IV-00261 | CC-21 | USD
Alder Fastener Works, East Foundry. Cutoff trace from NW-PO-00261; original invoice date 2026-11-11.

| Measure | Document currency |
|---|---|
| Invoice net | 2,328.04 |
| Tax | 0.00 |
| Gross | 2,328.04 |
| Posting state | paid |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00261 | 2026-11-11 | stock-clearing | 2,328.04 |
| INV-J-00261 | 2026-11-11 | trade-payables | -2,328.04 |
| PAY-J-00261 | 2026-11-26 | trade-payables | 2,328.04 |
| PAY-J-00261 | 2026-11-26 | cash-clearing | -2,328.04 |

Journal balance for the 4 lines attributable to NW-IV-00261: USD 0.00. Settlement evidence: PAY-00261 on 2026-11-26.

## NW-IV-00119 | CC-23 | USD
Tern Drive Works, North Depot. Cutoff trace from NW-PO-00119; original invoice date 2026-11-09.

| Measure | Document currency |
|---|---|
| Invoice net | 184,856.48 |
| Tax | 0.00 |
| Gross | 184,856.48 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00119 | 2026-11-09 | stock-clearing | 184,856.48 |
| INV-J-00119 | 2026-11-09 | trade-payables | -184,856.48 |

Journal balance for the 2 lines attributable to NW-IV-00119: USD 0.00. No settlement journal for this scheduled USD payable.

## NW-IV-00250 | CC-10 | USD
Umber Castings Works, River Assembly. Cutoff trace from NW-PO-00250; original invoice date 2026-11-09.

| Measure | Document currency |
|---|---|
| Invoice net | 5,440.16 |
| Tax | 0.00 |
| Gross | 5,440.16 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00250 | 2026-11-09 | stock-clearing | 5,440.16 |
| INV-J-00250 | 2026-11-09 | trade-payables | -5,440.16 |

Journal balance for the 2 lines attributable to NW-IV-00250: USD 0.00. No settlement journal for this scheduled USD payable.

## NW-IV-00108 | CC-12 | USD
Slate Controls Works, Mill Service. Cutoff trace from NW-PO-00108; original invoice date 2026-11-08.

| Measure | Document currency |
|---|---|
| Invoice net | 6,186.44 |
| Tax | 0.00 |
| Gross | 6,186.44 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00108 | 2026-11-08 | stock-clearing | 6,186.44 |
| INV-J-00108 | 2026-11-08 | trade-payables | -6,186.44 |

Journal balance for the 2 lines attributable to NW-IV-00108: USD 0.00. No settlement journal for this scheduled USD payable.

## NW-IV-00239 | CC-23 | CAD
Slate Drive Works, North Depot. Cutoff trace from NW-PO-00239; original invoice date 2026-11-08.

| Measure | Document currency |
|---|---|
| Invoice net | 16,125.75 |
| Tax | 806.29 |
| Gross | 16,932.04 |
| Posting state | scheduled |

| Journal | Date | Account | Signed amount |
|---|---|---|---|
| INV-J-00239 | 2026-11-08 | stock-clearing | 16,125.75 |
| INV-J-00239 | 2026-11-08 | trade-payables | -16,932.04 |
| INV-J-00239 | 2026-11-08 | input-tax | 806.29 |

Journal balance for the 3 lines attributable to NW-IV-00239: CAD 0.00. No settlement journal for this scheduled CAD payable.

## NW-IV-00097 | CC-01 | USD
Reed Motion Works, East Foundry. Cutoff trace from NW-PO-00097; original invoice date 2026-11-07.

| Measure | Document currency |
|---|---|
| Invoice net | 10,553.80 |
| Tax | 0.00 |
| Gross | 10,553.80 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00097-1 | bearing cage | 42 | BIN-03 |
| GR-00097-2 | thrust washer | 54 | BIN-03 |

Unposted MATCH-FAIL exposure: USD 10,553.80. No journal was found for NW-IV-00097; review the receipt before proposing any accrual.

## NW-IV-00228 | CC-12 | CAD
Reed Controls Works, Mill Service. Cutoff trace from NW-PO-00228; original invoice date 2026-11-07.

| Measure | Document currency |
|---|---|
| Invoice net | 37,124.57 |
| Tax | 1,856.23 |
| Gross | 38,980.80 |
| Posting state | hold |

| Receipt | Material | Physical units | Location |
|---|---|---|---|
| GR-00228-1 | relay board | 96 | BIN-01 |
| GR-00228-2 | terminal strip | 107 | BIN-01 |

Unposted MATCH-FAIL exposure: CAD 38,980.80. No journal was found for NW-IV-00228; review the receipt before proposing any accrual.
