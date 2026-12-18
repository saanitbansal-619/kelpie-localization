# Hardware bill of materials

This BOM lists the parts, fabricated pieces, and equipment for the current four-hydrophone prototype, with their procurement status. It is the source for **Appendix A — Purchased Items** in the senior design final report.

| File | Contents |
| --- | --- |
| [bill_of_materials.xlsx](bill_of_materials.xlsx) | Cost summary with formulas, master BOM, purchased and approved items, fabricated components, existing and shared equipment, historical estimates, and verification list |
| [bill_of_materials.csv](bill_of_materials.csv) | The same 39 master BOM records as the workbook's Master BOM sheet |
| [archive/DP2Costs_original.xlsx](../../archive/DP2Costs_original.xlsx) | Source cost spreadsheet, byte-identical to the supplied file. Original product URLs are kept there |

## Estimated, listed, and actual costs

| Term | Meaning | Total |
| --- | --- | ---: |
| Estimated | Planning values from the Bench Electronics Setup, Pinger, and Array Frame (Probable costs) worksheets | $1,355.99 |
| Listed order cost | The nine advisor-marked entries on the Final worksheet | $753.97 |
| Reported printing cost | ABS $28.00 and TPU $4.00, supplied by project author | $32.00 |
| Total documented project cost | Listed orders plus reported printing | $785.97 |
| Confirmed actual cost | Spending supported by a receipt, invoice, or delivery record | **Not verified** |

Advisor approval marks an entry for ordering. It does not show that the item was bought, delivered, or paid for. No purchase receipt, invoice, or delivery record is in the repository, so every Final entry has the status **Approved / listed for purchase** and the confirmed actual cost column is blank. A blank cost means unknown. It is not $0.00.

The Final worksheet records shipping, tax, and tariffs as $0.00 and leaves the order submission date blank. Funding source is VIP FUNDS and the purchase method is iBuy for all nine entries.

## Current prototype configuration

- Array: 3+1 layout, 250 mm triangle, H4 400 mm below the triangle, built on the V6 frame. Source: [V6 manufacturing note](../mechanical/documentation/README.md) and the [assembly photograph](../mechanical/photos/assembled_v6_frame.webp).
- Receive chain: four Aquarian S1f hydrophones, PCB Piezotronics 482C05 conditioner, Keysight MSOX2014A. Source: [acquisition notes](../../acquisition/README.md).
- Pinger: Arduino UNO R4 Minima driving a 40 kHz transmitter through a MOSFET stage. D9 is the carrier and D8 is the driver enable. Source: [pinger notes](../pinger/documentation/README.md).

V2 CAD in `archive/cad_v2/` and the Uno R3 sketch in `archive/firmware_uno_r3/` are historical and are not used as specifications here.

## Listed order cost by subsystem

| Subsystem | Listed order cost | Items | Items with no listed cost |
| --- | ---: | ---: | ---: |
| A. Hydrophone sensing | No listed cost | 2 | 2 |
| B. Signal conditioning and acquisition | $673.98 | 3 | 0 |
| C. Acoustic pinger | $67.99 | 6 | 1 |
| D. Mechanical structure | $12.00 | 6 | 5 |
| E. Additive manufacturing | No listed cost | 9 | 9 |
| F. Shared laboratory and Makerspace equipment | No listed cost | 3 | 3 |
| G. Historical or unselected components | No listed cost | 10 | 10 |
| **Total** | **$753.97** | **39** | **30** |

The listed order totals above exclude the separately reported $32.00 printing cost. The combined documented project cost is $785.97. The original workbook retains the procurement-only baseline; the supplemental CSV records the printing costs without allocating them arbitrarily to individual parts.

## Listed purchase entries

| Item ID | Item (Final worksheet wording) | Vendor | Listed order cost | Status |
| --- | --- | --- | ---: | --- |
| PNG-001 | Arduino UNO R4 Minima | Amazon | $20.00 | Approved / listed for purchase |
| PNG-002 | 40 kHz waterproof ultrasonic transmitter | Amazon | $7.99 | Approved / listed for purchase |
| PNG-004 | 12 V / ~2 A DC supply | Amazon | $15.00 | Approved / listed for purchase |
| PNG-005 | Breadboard | Amazon | $10.00 | Approved / listed for purchase |
| PNG-003 | Mosfet | Amazon | $15.00 | Approved / listed for purchase |
| DAQ-001 | PCB Piezotronics 482C05 — 4-channel IEPE signal conditioner | PCB Piezotronics | $632.00 | Approved / listed for purchase |
| DAQ-002 | BNC Male to Female | Amazon | $31.98 | Approved / listed for purchase |
| DAQ-003 | USB-C / USB 3.0 cable | Amazon | $10.00 | Approved / listed for purchase |
| MEC-001 | PVC Pipes | Home Depot | $12.00 | Approved / listed for purchase |
| | **Total** | | **$753.97** | |

Each Final entry appears once in the master BOM. Listed costs are line totals, not unit prices, unless the item is clearly sold as one unit.

## Fabricated components

V6 print quantities and PVC cuts from the [manufacturing note](../mechanical/documentation/README.md). Reported batch printing costs are $28.00 for ABS (six pieces) and $4.00 for TPU (nine pieces), totaling $32.00. Including $12.00 for PVC, documented mechanical cost is $44.00. Print time, material mass, and receipts remain unverified. See [fabrication_costs.csv](fabrication_costs.csv).

| Item ID | Part | Material | Quantity |
| --- | --- | --- | ---: |
| FAB-001 | Central hub (`central_hub`) | ABS | 1 |
| FAB-002 | Upper hydrophone mount (`upper_mount`) | ABS | 3 |
| FAB-003 | Lower mount body (`lower_mount_body`) | ABS | 1 |
| FAB-004 | Lower collar cap (`lower_collar_cap`) | ABS | 1 |
| FAB-005 | Upper insert (`upper_insert`) | TPU 92A | 3 |
| FAB-006 | Lower liner half (`lower_liner_half`) | TPU 92A | 2 |
| FAB-007 | Cable clip (`cable_clip`) | TPU 92A | 4 |
| FAB-008 | Radial PVC arm, 108.34 mm, cut from MEC-001 | PVC | 3 |
| FAB-009 | Vertical PVC mast, 312 mm, cut from MEC-001 | PVC | 1 |

That is 15 printed pieces from seven designs. The note gives a PVC total of 637.01 mm excluding kerf. The rounded cut lengths add to 637.02 mm.

Fasteners from the same note: 8 × M4 × 0.7 × 16 mm socket head screws, 2 × M4 × 20 mm screws, 10 × M4 hex nuts, and optional M4 washers (MEC-002 to MEC-005).

## Existing and shared equipment

| Item ID | Item | Status | Basis |
| --- | --- | --- | --- |
| MEC-002 to MEC-005 | M4 screws, nuts, and washers | Existing inventory | Source lists "Screws, nuts, washers" as Available. Exact sizes on hand not recorded |
| MEC-006 | Zip ties / Velcro straps | Existing inventory | Source status Available |
| SHR-001 | Keysight MSOX2014A oscilloscope | Unverified | Named in the acquisition notes. Ownership or loan not documented |
| SHR-002 | 3D printer for ABS and TPU | Unverified | V6 note names GrabCAD Print. Printer and owner not recorded |
| SHR-003 | Measuring tape | Existing inventory | Source status Available |

No bench power supply, measuring tool other than the tape, or jumper wire is recorded in the source spreadsheet or the repository, so none is listed.

## Outstanding verification

The workbook's Verification Required sheet lists 31 items. The main open questions are:

- **Purchase status.** Receipts, invoices, or delivery records for the nine Final entries. Until then, actual expenditure is not verified.
- **Hydrophones.** The four Aquarian S1f units and their cables do not appear in any worksheet. Cost, vendor, and source are unknown.
- **Quantities and package sizes.** The number of BNC cables in the $31.98 entry (the bench sheet says four are needed), the number of PVC pipes in the $12.00 entry, and units per package for the transmitter, MOSFET module, and breadboard.
- **Pinger parts.** Resistors, including the D8 pull-down, were estimated at $5.00 but are not in the Final list. The pinger notes still say the supply and transducer are not selected, while the Final list includes both.
- **Fabrication.** Printing receipts, material use, and as-cut PVC lengths.
- **Source links.** On the Pinger sheet, the Arduino cell's hyperlink points to the CN0582 page, and the 12 V supply cell's hyperlink points to a BNC-to-SMA cable listing. The BOM uses the displayed link text. The original links remain in the archived workbook.
- **Manufacturers.** Names taken from Amazon listing titles (MOOKEERF, KAKAPOZO, HiLetgo IRF520, BOJACK, Charlotte Pipe) are marked unverified.

## Historical estimates

The Historical Estimates sheet copies all 23 rows from the three planning worksheets: Bench Electronics Setup $1,261.00, Pinger $72.99, and Array Frame $22.00. Items not carried into the current prototype are in subsystem G. They include the PicoScope 2405A ($589.00 estimate), CN0582 evaluation software, and the tetrahedral and pre-V6 frame parts. Product URLs in the BOM have tracking parameters removed.
