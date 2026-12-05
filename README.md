LoRaShield-PQ
Experimental Testbed and Cryptographic Benchmarking
This repository accompanies LoRaShield-PQ and documents the heterogeneous experimental environment designed to evaluate the practical feasibility and computational efficiency of cryptographic operations in LEO-assisted drone communication networks. The setup represents four entities: a sensing node, a drone gateway, a low Earth orbit (LEO) satellite emulator, and a control center (CC).
1. Experimental Testbed Architecture
<p align="center">
  <img src="assets/testbed_schematic.png" alt="LoRaShield-PQ testbed showing an ESP32 sensing node, Raspberry Pi drone gateway, Raspberry Pi LEO emulator, and laptop control center connected through Wi-Fi and LoRa RF" width="900">
</p><p align="center"><em>Figure 1. Schematic of the heterogeneous experimental testbed for LoRaShield-PQ.</em></p>The sensing node communicates with the drone gateway through Wi-Fi. The drone gateway connects to the LEO emulator through a point-to-point LoRa RF link. The emulator uses two independent LoRa interfaces to relay messages bidirectionally between the drone gateway and the CC. Four SX1262-based interfaces are represented in the schematic: one at the drone gateway, two at the LEO emulator, and one at the CC.
ESP32 sensing node
        ↕ Wi-Fi (IEEE 802.11 b/g/n)
Raspberry Pi 4B — Drone gateway
        ↕ LoRa RF (SX1262)
Raspberry Pi 4B — LEO emulator (two LoRa interfaces)
        ↕ LoRa RF (SX1262)
Dell laptop — Control center
The LEO emulator is a terrestrial relay platform, not a physical satellite. Configurable propagation delays and packet-loss conditions may be introduced to emulate selected LEO communication characteristics. The schematic represents the intended connectivity; it is not a photograph of a deployed testbed.
2. Hardware Configuration
Entity	Hardware	Processor	Memory / storage	Communication interface
Sensing node	ESP32-DevKitC V4 (ESP32-WROOM-32E)	32-bit dual-core Xtensa LX6, up to 240 MHz	520 KB SRAM; 4 MB SPI flash	Wi-Fi
Drone gateway	Raspberry Pi 4 Model B	64-bit quad-core ARM Cortex-A72	4 GB LPDDR4 RAM	Wi-Fi; one SX1262 LoRa interface
LEO emulator	Raspberry Pi 4 Model B	64-bit quad-core ARM Cortex-A72	4 GB LPDDR4 RAM	Two SX1262 LoRa interfaces
Control center	Dell Inspiron 14 7420	Intel Core i7-1235U; reported operating frequency 3.3 GHz	32 GB RAM	One SX1262 LoRa interface


3. Software and Implementation Environment
3.1. Sensing Node (ESP32)
The sensing-node cryptographic operations are implemented in C using the following development environment:
- ESP-IDF v5.3.5
- Xtensa GCC 13.2.0
- Mbed TLS cryptographic library
- Reference implementation of Kyber-512
- ESP-IDF microsecond-resolution timer (esp_timer_get_time())
The ESP32 serves as the resource-constrained platform for evaluating the execution cost of cryptographic operations.
3.2. Drone Gateway and Control Center
Cryptographic operations at the drone gateway and CC are implemented in Python. The CC runs Ubuntu 22.04 LTS. The Python implementation uses the following libraries:
Library	Purpose
cryptography	AES-128-GCM authenticated encryption and decryption
ecdsa	Elliptic curve point multiplication and addition over NIST P-256
kyber-py	Kyber-512 encapsulation and decapsulation
hashlib	SHA-256 hashing
time	High-resolution execution-time measurement using perf_counter_ns()
Custom routines	Gaussian sampling, characteristic function and reconciliation function


3.3. LEO Emulator
The Raspberry Pi-based LEO emulator provides a relay between the drone gateway and CC using two independent LoRa interfaces. Selected propagation-delay and packet-loss conditions can be configured to study their potential impact on communication performance.
4. Cryptographic Parameters
Parameter	Value
Polynomial degree (N)	2048
Modulus (q)	23,068,673
Gaussian distribution parameter (sigma)	3.2
Symmetric authenticated encryption	AES-128-GCM
Elliptic curve	NIST P-256
Key encapsulation mechanism	Kyber-512
Hash function	SHA-256


Kyber-512 is identified here by the implementation name used in the supplied benchmark description; it should not be assumed to be interchangeable with the standardized ML-KEM-512 without verifying the implementation.
5. Benchmark Methodology
The documented measurement configuration uses 10 warm-up iterations followed by 100 measurement iterations for each cryptographic operation. Warm-up iterations are excluded from the recorded measurements to reduce the influence of initialization overhead.
Measurement setting	Value
Warm-up iterations	10
Measurement iterations	100
ESP32 timer	esp_timer_get_time() (microseconds)
Python timer	time.perf_counter_ns() (nanoseconds)
Output format	CSV


Individual execution times are recorded in CSV format for subsequent statistical analysis. For comparison in milliseconds, divide ESP32 microsecond measurements by 1,000 and Python nanosecond measurements by 1,000,000. Benchmark parameters, platform configurations, and measurement units should be kept consistent when comparing implementations. Cryptographic operation execution time should be distinguished from end-to-end network latency.
6. Download and Run the ESP32 Benchmark
Download the complete ESP32 project from the repository's Releases page.

Release asset: esp32_benchmark.zip

The archive is intended to retain the source code, project configuration, build files and compiled firmware (mergedbinary.bin). It is distributed as a release asset rather than committed directly to the main branch.
6.1. Build from Source
1. Install and activate ESP-IDF v5.3.5 with the ESP32 toolchain.
2. Extract esp32_benchmark.zip and locate the project directory containing the top-level CMakeLists.txt.
3. Connect the ESP32 development board through USB.
4. In an activated ESP-IDF terminal, run the following commands from the project directory:
idf.py set-target esp32
idf.py build
idf.py -p PORT flash monitor
Replace PORT with the board's serial port (for example, COM3 on Windows or /dev/ttyUSB0 on Linux). If the extracted build directory contains cached paths from a different machine, use a clean build directory before rebuilding. Preserve a copy of the supplied firmware and configuration before cleaning or changing the target.
6.2. Use the Precompiled Firmware
The supplied merged firmware is expected to be located under build/mergedbinary.bin in the archive. Before flashing it, verify the target chip, flash configuration, image offset, and compatible flashing command against the original build configuration. Do not assume an arbitrary flash offset. Alternatively, use the source-based build and flash procedure above.
7. Python Benchmark Environment
On the drone gateway and CC, prepare an isolated Python environment. For example, on Linux:
python3 -m venv .venv
source .venv/bin/activate
python -m pip install cryptography ecdsa kyber-py
hashlib and time are included in the Python standard library. Run the corresponding benchmark scripts provided in the repository using python <script_name>.py, replacing the placeholder with the actual filename. Use the documented cryptographic parameters and iteration counts, and retain the generated CSV outputs. If the implementation supplies a dependency lock file or explicit version requirements, use those versions instead of unpinned installations.
8. Testbed Setup
1. Configure the ESP32 and drone gateway on the same Wi-Fi network.
2. Connect one SX1262-based LoRa interface to the drone gateway.
3. Connect two independently configurable SX1262-based interfaces to the LEO emulator, one for each relay link.
4. Connect one SX1262-based LoRa interface to the CC laptop.
5. Configure compatible LoRa radio parameters at both ends of each link, using frequencies and transmit-power settings permitted at the deployment location.
6. Verify Wi-Fi connectivity and each LoRa RF link separately before testing bidirectional relaying.
7. Where supported by the relay implementation, configure propagation-delay and packet-loss conditions and record their values for each experiment.
The exact serial interface, radio settings, network addresses, relay software configuration and dependency versions must be taken from the actual implementation and hardware setup; these are not specified in the supplied testbed description.
9. Evaluation Scope and Reproducibility
The heterogeneous configuration is designed to support evaluation of:
- Computational overhead of individual cryptographic operations.
- Communication cost of protocol messages.
- Authentication latency across the communication path.
- Practical feasibility across resource-constrained and general-purpose devices.
- Comparative evaluation under consistent hardware and measurement conditions.
For reproducibility, record hardware and software versions, cryptographic parameters, iteration counts, timing units, radio settings, emulation conditions, and raw CSV measurements for each experiment. The presence of a testbed schematic or standalone cryptographic benchmark does not by itself establish that complete end-to-end protocol execution or comparative network experiments have been performed.
