# Low-Cost 868 MHz Ground Station for Direct-to-Satellite IoT

A low-cost ground station that receives LoRa packets from satellites in low Earth orbit, built on the open-source [TinyGS](https://tinygs.com) network. Research project (REP, 10 ECTS) at INSA Lyon, Telecommunications department, autumn 2026.

The project builds the station, designs and builds its antenna, and runs a measurement campaign: what reception data (RSSI, SNR, frequency error, pass geometry) shows about LoRa on a satellite link.

> **Status (12/2026):** work in progress. The self-built ¼λ ground plane antenna is **built and tuned with a vector network analyser: S11 = −17.6 dB (SWR 1.3) at 868.3 MHz** ([result](#measured-result)). It has been connected to the station since 30 Nov 2026. No packets yet: the **local noise floor is 13–28 dB above the theoretical value** ([noise floor](#noise-floor)), which limits reception more than the antenna does. An LNA with a SAW filter is on order. This README is updated as the project advances.

## Why 868 MHz

TinyGS recommends 433 MHz for new stations because most LoRa satellites transmit there. This project uses **868 MHz on purpose**: it is the European LoRaWAN band, and the topic is Direct-to-Satellite IoT, where devices connect to a satellite without a terrestrial gateway.

What that means in practice:

- **Few satellites.** On 10/2026, TinyGS lists 17 satellites in the 868–915 MHz range: ConnectaIoT-1…16 and KOSAR 1.5 868.
- **Few packets.** Stations in the TinyGS community report about 5–10 packets per day at 868 MHz with a preamplifier.
- **Encrypted payloads.** ConnectaIoT satellites send encrypted LoRaWAN frames. The content cannot be decoded, but RSSI, SNR, frequency error and timestamp are still recorded. Those are the quantities the measurement campaign needs.

The 868 MHz board cannot hear 433 MHz satellites with any setting: its RF front end is tuned to the band.

## Hardware

Signal chain:

```
[¼λ ground plane antenna, 869.5 MHz]
        │  SMA
[SAW filter + LNA]            on order (Dec 2026)
        │  SMA extension 1 m + SMA → u.FL pigtail, 15 cm
[Heltec WiFi LoRa 32 V3]      ESP32-S3 + SX1262
        │  Wi-Fi → MQTT
[TinyGS network]
```

Design principle (revised Dec 2026): **LNA at the antenna, board away from it.** The original plan kept the board next to the antenna to avoid cable loss. The noise measurements showed that the board, its power supply and the laptop are possible noise sources. With the LNA directly below the antenna, the loss of a 1 m cable after it is negligible, so the board can sit away from the antenna.

Full parts list: [`hardware/BOM.md`](hardware/BOM.md).

## Setup (preliminary)

Tested with Heltec WiFi LoRa 32 V3 (868 MHz) on macOS and Chrome.

1. **Connect the antenna before powering the board.** Receiving without an antenna is harmless, but transmitting without one can damage the radio.
2. **Flash TinyGS** from [installer.tinygs.com](https://installer.tinygs.com) in Chrome: *Automatic Setup* with *Erase device*.
   - If you see *"Failed to open serial port"*, close other TinyGS tabs and reconnect the USB cable.
3. **Connect the board to Wi-Fi** through its configuration portal.
4. **Register the station:** get a one-time password from the board's OLED, log in through the TinyGS Telegram bot (`/weblogin`) and create a *New Station* on the dashboard.
5. **Set the board type** on the station's own page. If the console shows *"Radio Status: Error: null"* or *"Band: null"*, the board type is missing.
6. **Select the band:** *OPERATE → Auto Tune → 868-915*. The default is 433 MHz, which an 868 MHz board cannot receive.
   - *Antenna range* under *EDIT STATION* does **not** set the tuned band. Only Auto Tune does.
7. **Keep transmission disabled.** The optional LNA is receive-only and can be damaged by transmitting through it.

**Doppler compensation** (*OPERATE → Enable Doppler Compensation by TLE*): the firmware tunes the radio to nominal frequency + offset + Doppler computed from the TLE, and updates the correction when the error exceeds 1200 Hz (`Radio.cpp`). With compensation on, the reported *frequency error* is the **residual** error, not the full Doppler shift. Take this into account in any Doppler analysis.

## Antenna: ¼λ ground plane

| | Design | As built |
|---|---|---|
| Frequency | 869.5 MHz (ConnectaIoT downlink ≈ 869.525 MHz) | resonance ≈ 902 MHz, S11 < −10 dB from ≈ 835 to 954 MHz |
| Wavelength λ | 345 mm | |
| Radiator | λ/4 = 86.2 mm; cut long, trimmed to resonance | ≈ 80 mm above the flange (preliminary, to be measured) |
| Radials | 4 × ≈ 90 mm, bent 45° downwards | 89.4 ± 0.5 mm from the centre pin, bent ≈ 12 mm from the centre; tip-to-tip 133 mm in both pairs (= 45°) |
| Wire | solid copper | H07V-U 2.5 mm², insulation stripped, Ø 1.78 mm |
| Feed | SMA female panel connector, 4-hole flange | radials clamped to the flange with M2 screws, radiator soldered to the centre pin |
| Feed impedance | ≈ 50 Ω without a matching network (bending the radials 45° down raises the feed resistance from ≈ 24 Ω with horizontal radials, NEC model) | SWR 1.3 at 868.3 MHz |
| Pattern | omnidirectional in azimuth, strongest at low elevation, null at zenith; linear vertical polarisation | not measured |

Why a ground plane rather than a circularly polarised antenna: at 5–10 packets per day, time on air matters more than pattern optimisation. A ground plane can be built in one session, needs no matching network, and its pattern is simple to model (NEC), so RSSI can be corrected for antenna gain as a function of elevation.

### Build

Tools: soldering station, flux, vice, pliers, 2 mm drill bit (as a mandrel), calipers, multimeter.

| | Step |
|---|---|
| <img src="docs/img/01_parts.jpg" width="260" alt="Parts"> | **1. Parts.** Heltec board, SMA panel connector, SMA → u.FL pigtail, solid copper wire, screws. *The cable lugs in this photo were later dropped (see Lessons learned).* |
| <img src="docs/img/02_straighten_wire.jpg" width="260" alt="Straightening"> | **2. Straighten the wire.** Clamp ≈ 60 cm of stripped wire in a vice and pull. The wire work-hardens and stays straight. Then cut 4 × 100 mm radials and one radiator, longer than needed. |
| <img src="docs/img/03_loop_washer_nut.jpg" width="260" alt="Loop, washer, nut"> | **3. Clamp the radials.** Bend a loop around a 2 mm drill bit and flatten it. Stack on each M2 screw: head → flange → loop → washer → nut. Without the washer the loop slips out. No solder needed. |
| <img src="docs/img/04_radials_mounted.jpg" width="260" alt="Radials mounted"> | **4. All four radials**, pointing outwards along the flange diagonals. |
| <img src="docs/img/05_radial_length.jpg" width="260" alt="Radial length"> | **5. Measure** each radial from the centre pin to its tip. |
| <img src="docs/img/07_radiator_before_tuning.jpg" width="260" alt="Radiator"> | **6. Solder the radiator** onto the centre pin, keeping it vertical. *Shown before tuning (≈ 106 mm).* |
| <img src="docs/img/06_continuity_check.jpg" width="260" alt="Continuity check"> | **7. Multimeter check.** Radial ↔ flange: closed. Radiator ↔ flange and radiator ↔ radial: open (no short). |
| <img src="docs/img/08_assembled_before_tuning.jpg" width="260" alt="Assembled"> | **8. Bend the radials 45° down**, ≈ 12 mm from the centre. Check: tips of opposite radials 133 mm apart. *Shown before tuning.* |

**Tuning.** Connect the antenna to a VNA, let it hang free, and sweep 600–1100 MHz first to find the resonance. Shorten the radiator in small steps. One millimetre moves the resonance by roughly 10 MHz (estimate), and length cannot be added back: during this build the radiator was cut too short twice and had to be replaced.

### Measured result

![S11 of the ground plane antenna](data/derived/vna/2026-11-25_gp868_S11.png)

| Quantity | Value |
|---|---|
| S11 at 868.3 MHz | −17.6 dB (6 readings, −17.51 … −17.65 dB) |
| SWR at 868.3 MHz | 1.31 |
| S11 at 869.5 MHz | ≈ −18 dB (< 2 % of the power reflected) |
| Minimum | ≈ 902 MHz, ≈ −33 dB |
| S11 < −10 dB | ≈ 835–954 MHz |

Measured on 25 Nov 2026 with a Rohde & Schwarz FSH8 in reflection mode, final radiator. The curve was digitised from a photo of the instrument screen ([data and scripts](data/derived/vna/)). The digitised value at 868.3 MHz (−17.67 dB) agrees with the instrument marker (−17.60 dB).

The resonance sits ≈ 30 MHz above the target, so the radiator is slightly short. At 869.5 MHz the match is still well inside the −10 dB limit, so tuning stopped there.

**Caveat:** the display showed `(fcal?)`, and the Smith chart suggests the short test cable was still part of the measurement. The cable rotates the phase but barely changes |S11|, so only |S11| and SWR are reported, not the impedance.

### Lessons learned

- **Check the connector drawing before ordering screws.** M3 screws did not fit the flange holes. Forced in, they cut threads into the brass, and one flange corner cracked. M2 screws fit loosely and put no stress on the flange.
- **Skip the cable lugs.** Solder would not wet them, and crimping did not hold the solid wire. Clamping a copper loop under a washer has fewer joints and a shorter RF path. <img src="docs/img/lesson_cable_lugs.jpg" width="260" alt="Abandoned cable lugs">
- **Check the soldering iron tip first.** With an oxidised tip, solder balled up even at 365 °C.
- **Straighten solid wire before cutting**, or the radials stay wavy and their lengths are inaccurate.
- **Trim in small steps near the target.** Two over-trims cost a radiator.

A 3D-printed jig to hold the radials at 45° and mount the antenna on a mast is planned.

## Noise floor

The TinyGS firmware shows a noise floor on the board's own web dashboard (open the board's IP address in a browser). It is not shown on tinygs.com. The readings fluctuate, so each value is a range over a few minutes.

| Date | Site | Antenna | Frequency / BW | Noise floor | Theoretical¹ | Excess |
|---|---|---|---|---|---|---|
| 1 Dec 2026 | urban residence, 6th floor | indoors, behind the window | 866.67 MHz / 62.5 kHz | −111 … −103 dBm | −120 dBm | 9–17 dB |
| 1 Dec 2026 | urban residence, 6th floor | outside, window sill | 869.52 MHz / 125 kHz | −95 … −89 dBm | −117 dBm | 22–28 dB |
| 1 Dec 2026 | INSA Lyon, I-Factory top floor | roof level | 863.40 MHz / 125 kHz | −104 … −97 dBm | −117 dBm | 13–20 dB |

¹ −174 dBm/Hz + 10·log₁₀(BW) + 6 dB (SX1262 noise figure). The TinyGS community considers ≤ −115 dBm (125 kHz, no preamplifier) a good station. Data: [`data/derived/noise/`](data/derived/noise/).

**What it means.**
- **The antenna is not the bottleneck.** S11 = −17.6 dB costs less than 0.1 dB.
- **Rough link budget (estimate).** Assuming a 27 dBm satellite transmitter, the signal at the ground is about −118 dBm at zenith and about −128 dBm near the horizon. At a −89 dBm noise floor, SF10 needs at least about −104 dBm, so nothing can be decoded.
- **Indoors is quieter but not better.** The glass attenuates the satellite signal as much as the interference.
- **Readings at different frequencies are not strictly comparable.** Auto Tune switches satellites. 869.525 MHz is also the LoRaWAN downlink frequency used by terrestrial gateways.

**Next steps.**
1. Add the LNA + SAW filter. The filter removes out-of-band signals such as cellular at 800/900 MHz, but not interference inside the band.
2. Move the board 1 m away from the antenna, and run it on a separate power supply instead of the laptop.
3. Measure the noise floor vs. time of day (experiment C below).

## Measurement plan

Planned experiments:

- **A. LNA on vs. bypassed**: same antenna, same site, alternating.
- **B. Stock antenna vs. ground plane**: same site, the stock helical antenna gives the baseline.
- **C. Noise floor vs. time of day**: fixed frequency (Auto Tune off, one satellite), same site, antenna, power source and phone distance. Five readings per slot (07, 12, 18, 23 and optionally 03 h), on two weekdays and one weekend day. Hypothesis: interference follows human activity, so it is lowest at night and on weekends.

Data handling:

- Each received packet is logged locally from the station's MQTT feed, in addition to the TinyGS server.
- The TLE valid at reception time is archived daily. TLEs go stale within days, and elevation angles are reconstructed afterwards from timestamp, satellite ID, station position and TLE.
- Raw data is write-once. All cleaning happens in scripts that write to `data/derived/`.

## Repository structure

```
hardware/          parts list (BOM); antenna jig and enclosure models later
docs/img/          build photos
data/raw/          received packets as logged, never edited
data/derived/      cleaned tables joined with pass geometry
data/derived/vna/  antenna S11 measurement: digitised data, chart, scripts
data/derived/noise/ noise floor log
data/tle/          orbital elements used, by date
```

## Acknowledgements

Built on [TinyGS](https://github.com/G4lile0/tinyGS) and its community. Research project at INSA Lyon, supervised by Carlos Fernandez Hernandez.
