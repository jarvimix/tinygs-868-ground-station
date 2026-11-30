# Bill of Materials (preliminary)

Status 11/2026. **Core** is what the station needs to run with the self-built antenna. **Upgrade** items are optional, and each one has a stated benefit.

## Core

| Part | Qty | Purpose | Link | Status |
|---|---|---|---|---|
| Heltec WiFi LoRa 32 V3, 868 MHz, with stock antenna | 1 | Receiver: ESP32-S3 + SX1262, runs TinyGS. Stock antenna is the baseline for experiment B | [Heltec docs](https://wiki.heltec.org/docs/devices/open-source-hardware/esp32-series/lora-32/wifi-lora-32-v3/) | ✅ |
| USB-C cable + 5 V power supply | 1 | Power for the board | [Raspberry Pi PSU](https://www.ldlc.com/fiche/PB00273949.html) | ⬜ |
| SMA female panel connector, 4-hole flange (12.5 mm) | 1 | Antenna feed: radiator soldered to the centre pin, radials clamped to the flange. Buy a pack: a spare is useful if a flange cracks or the radiator is over-trimmed | [Amazon, 5 pcs](https://www.amazon.fr/dp/B0DQD4537B) | ✅ used |
| Solid copper wire H07V-U 2.5 mm² (conductor Ø 1.78 mm) | 1 m | Radiator and radials, insulation stripped. Stretch before cutting | [Amazon](https://www.amazon.fr/dp/B071V7VDSG) | ✅ used |
| SMA male → u.FL pigtail, RG178, 15 cm | 1 | Antenna to board. u.FL tolerates few mating cycles, so connect once and switch at the SMA end | [Amazon, 5 pcs](https://www.amazon.fr/dp/B0932CJF93) | ✅ |
| M2 screws + nuts + washers | 4 + 4 + 4 | Radials to flange. **Not M3:** M3 does not fit the flange holes | hardware store / FabLab | ✅ used |
| M3 × 16 mm screws | 4 | 3D-printed jig and mast adapter | [Amazon](https://www.amazon.fr/dp/B0DHPJJ3KG) | ⬜ |
| 3D-printed jig + mast adapter | 1 | Holds radials at 45° and mounts the antenna | printed at FabLab | ⬜ planned |
| Vector network analyser (VNA) | 1 | Tunes the radiator to resonance and gives the S11 curve; without it the tuning is an estimate | lab equipment (R&S FSH8) | ✅ used |

**Dropped during the build:** cable lugs (solder would not wet them, crimping did not hold solid wire) and M3 × 10 mm screws (did not fit the flange). See *Lessons learned* in the [README](../README.md#lessons-learned).

## Upgrade

| Part | Qty | Purpose | Link | Status |
|---|---|---|---|---|
| SAW filter + LNA, 868 MHz | 1 | ≈ 4–5 dB better sensitivity; experiment A. **The strongest single upgrade:** the 5–10 packets/day reported at 868 MHz were measured with a preamplifier | [Kubii](https://www.kubii.com/fr/modules-de-reseaux/3349-1311-modules-amplificateurs-lna-avec-filtre-saw-3272496306646.html) (47.64 €, 08/10/2026) | ❓ |
| SMA male – SMA male cable | 1 | Antenna to LNA inside the enclosure | [WiMo 40310-SMSM15](https://www.wimo.com/fr/40310-smsm15) | ❓ |
| Power bank, 10 000 mAh, 2 × USB-C, always-on / low-current mode | 1 | Outdoor power for board + LNA (≈ 2 days) | — | ❓ |
| PVC tube Ø 40 mm + mount | 1 m | Lifts the antenna above surrounding obstacles on a roof site | [Leroy Merlin](https://www.leroymerlin.fr/produits/tube-pvc-evacuation-diam-40-62256285.html) | ❓ |
| 3D-printed enclosure (board only, or board + LNA) | 1 | Weather protection for an outdoor site | printed at FabLab | ❓ |

Status: ✅ in hand · ⬜ to source · ❓ availability being checked
