# LoRaShield-PQ

## Overview

LoRaShield-PQ is a post-quantum security protocol designed for
LEO-assisted drone communication environments. This repository
provides the experimental implementation, cryptographic benchmarking
code, compiled firmware, and testbed configuration to support
practical performance evaluation and research reproducibility.

The experimental evaluation focuses on computational efficiency,
communication overhead, authentication latency, and the practical
feasibility of cryptographic operations across heterogeneous
hardware platforms.

## 1. Experimental Testbed Architecture

The experimental testbed comprises four principal entities:

- Resource-constrained sensing node
- Drone gateway
- LEO satellite emulator
- Control center (CC)

The heterogeneous experimental configuration represents a
LEO-assisted drone communication environment using Wi-Fi and
point-to-point LoRa RF communication interfaces.

<p align="center">
  <img src="assets/testbed_schematic.png" width="950">
</p>

<p align="center">
  <b>Figure 1. Experimental testbed architecture for LoRaShield-PQ.</b>
</p>

The communication architecture consists of the following links:

| Communication Link | Technology |
|---|---|
| Sensing node ↔ Drone gateway | IEEE 802.11 b/g/n Wi-Fi |
| Drone gateway ↔ LEO emulator | SX1262-based LoRa RF |
| LEO emulator ↔ Control center | SX1262-based LoRa RF |

All communication links support bidirectional message exchange.
The LEO emulator incorporates two independent LoRa interfaces
to facilitate message forwarding between the drone gateway
and the control center.

## 2. Hardware Configuration

### 2.1. Sensing Node

The sensing node is implemented using an ESP32 development board
to represent a resource-constrained IoT device.

| Parameter | Specification |
|---|---|
| Development board | ESP32-DevKitC V4 |
| Module | ESP32-WROOM-32E |
| Processor | 32-bit dual-core Xtensa LX6 |
| Maximum clock frequency | 240 MHz |
| SRAM | 520 KB |
| SPI flash memory | 4 MB |
| Communication interface | IEEE 802.11 b/g/n Wi-Fi |
| Programming language | C |
| Development framework | ESP-IDF v5.3.5 |
| Compiler | Xtensa GCC 13.2.0 |

The ESP32 platform is used to evaluate the computational
feasibility and execution overhead of cryptographic operations
on resource-constrained sensing devices.

### 2.2. Drone Gateway

The drone gateway is represented by a Raspberry Pi 4 Model B.

| Parameter | Specification |
|---|---|
| Hardware platform | Raspberry Pi 4 Model B |
| Processor | 64-bit quad-core ARM Cortex-A72 |
| RAM | 4 GB LPDDR4 |
| Sensing node interface | Wi-Fi |
| LEO emulator interface | SX1262 LoRa transceiver |
| Programming language | Python |

The drone gateway communicates with the sensing node through
Wi-Fi, performs the required cryptographic operations, and
forwards protocol messages to the LEO satellite emulator
through the LoRa RF interface.

### 2.3. LEO Satellite Emulator

The LEO satellite emulator is implemented using a Raspberry
Pi 4 Model B equipped with two independent LoRa interfaces.

| Parameter | Specification |
|---|---|
| Hardware platform | Raspberry Pi 4 Model B |
| Processor | 64-bit quad-core ARM Cortex-A72 |
| RAM | 4 GB LPDDR4 |
| Communication interfaces | Two SX1262 LoRa transceivers |
| Primary functionality | Bidirectional message relaying |
| Network emulation | Configurable propagation delay and packet loss |

The LEO emulator facilitates communication between the drone
gateway and the control center.

Configurable propagation delays and packet-loss conditions
can be introduced to emulate selected communication
characteristics of LEO-assisted networks.

The emulator represents selected network-level characteristics
of satellite communication rather than an actual orbital
satellite deployment.

### 2.4. Control Center (CC)

The control center is represented by a laptop with higher
computational resources for executing authentication,
key establishment, and other cryptographic operations.

| Parameter | Specification |
|---|---|
| Hardware platform | Dell Inspiron 14 7420 |
| Processor | Intel Core i7-1235U |
| Reported operating frequency | 3.3 GHz |
| RAM | 32 GB |
| Operating system | Ubuntu 22.04 LTS |
| Communication interface | SX1262 LoRa transceiver |
| Programming language | Python |

## 3. Communication Environment

The experimental testbed incorporates two wireless
communication technologies.

### Wi-Fi Communication

The sensing node and drone gateway communicate through
an IEEE 802.11 b/g/n wireless interface.

This interface facilitates message exchange between the
resource-constrained ESP32 sensing node and the Raspberry
Pi-based drone gateway.

### LoRa RF Communication

SX1262-based LoRa transceivers are used to establish
point-to-point wireless communication between:

- Drone gateway and LEO satellite emulator.
- LEO satellite emulator and control center.

The LEO emulator uses two independent LoRa interfaces,
one for each communication link.

The complete testbed configuration requires:

| Hardware Component | Quantity |
|---|---:|
| ESP32-DevKitC V4 | 1 |
| Raspberry Pi 4 Model B | 2 |
| SX1262 LoRa transceiver | 4 |
| Control center laptop | 1 |

## 4. Software and Implementation Environment

The cryptographic operations are implemented in C and Python
according to the computational capabilities and development
environments of the participating devices.

### ESP32 Implementation

The sensing-node implementation uses:

- C programming language
- ESP-IDF v5.3.5
- Xtensa GCC 13.2.0
- Mbed TLS cryptographic library
- Kyber-512 reference implementation

### Python Implementation

The drone gateway and control center implementations use
the following Python libraries and custom routines:

| Library | Functionality |
|---|---|
| cryptography | AES-128-GCM encryption and decryption |
| ecdsa | Elliptic curve point multiplication and addition |
| kyber-py | Kyber-512 encapsulation and decapsulation |
| hashlib | SHA-256 hashing |
| time | High-resolution execution-time measurement |
| csv | Benchmark result recording |
| Custom Python routines | Gaussian sampling and reconciliation operations |

Elliptic curve operations are performed over the NIST P-256
curve. Gaussian sampling, the characteristic function,
and the reconciliation function are implemented using
custom routines.

## 5. Cryptographic Parameters

The following cryptographic parameters are used in the
experimental benchmarking environment.

| Parameter | Value |
|---|---|
| Polynomial degree (N) | 2048 |
| Modulus (q) | 23068673 |
| Gaussian distribution parameter (sigma) | 3.2 |
| Hash function | SHA-256 |
| Symmetric encryption | AES-128-GCM |
| Elliptic curve | NIST P-256 |
| Post-quantum KEM | Kyber-512 |

The polynomial degree, modulus, and Gaussian distribution
parameter are associated with the custom lattice-based
operations and reconciliation routines, rather than the
internal parameter set of Kyber-512.

## 6. Experimental Benchmarking Methodology

To improve measurement reliability and reduce the influence
of initialization overhead, each cryptographic operation
is evaluated using warm-up and measurement iterations.

| Benchmark Parameter | Configuration |
|---|---|
| Warm-up iterations | 10 |
| Measurement iterations | 100 |
| ESP32 timing function | esp_timer_get_time() |
| Python timing function | perf_counter_ns() |
| Reported execution-time unit | Milliseconds (ms) |
| Result storage format | CSV |

Warm-up iterations are excluded from the reported
computational cost measurements.

Individual execution times are recorded in CSV format
for subsequent statistical analysis and computational
cost evaluation.

The experimental methodology supports consistent evaluation
of the proposed and competing protocols across devices
with different computational capabilities.

## 7. Installation and Execution

### 7.1. ESP32 Benchmark Implementation

The complete ESP32 benchmarking project is available
under the GitHub Releases section.

[Download ESP32 Benchmark Implementation](../../releases/tag/v1.0.0)

The downloadable archive includes:

- C source code.
- ESP-IDF project files.
- Cryptographic implementations.
- Configuration files.
- Build files.
- Compiled firmware (mergedbinary.bin).

#### Building the ESP32 Project

Install and configure ESP-IDF v5.3.5 before compiling
the project.

Official installation documentation:

https://docs.espressif.com/projects/esp-idf/en/v5.3.5/esp32/get-started/

Extract the downloaded archive and open the project
directory using the ESP-IDF terminal.

Set the target device:

```bash
idf.py set-target esp32
```

Compile the project:

```bash
idf.py build
```

Connect the ESP32 development board using a USB cable
and flash the compiled firmware:

```bash
idf.py -p PORT flash
```

Monitor the benchmark execution:

```bash
idf.py -p PORT monitor
```

Replace `PORT` with the corresponding serial port
of the ESP32 development board.

For example, on Windows:

```bash
idf.py -p COM3 flash monitor
```

On Linux:

```bash
idf.py -p /dev/ttyUSB0 flash monitor
```

The precompiled `mergedbinary.bin` is also included
in the downloadable archive. When using this binary,
ensure that the target device, flash layout, and
flashing offset match the original build configuration.

### 7.2. Python Benchmark Implementation

Python-based cryptographic benchmarks are intended
for execution on the Raspberry Pi-based drone gateway
and the laptop-based control center.

Create a Python virtual environment:

```bash
python3 -m venv venv
```

Activate the environment on Linux:

```bash
source venv/bin/activate
```

Install the required libraries:

```bash
pip install cryptography ecdsa kyber-py
```

The hashlib, time, and csv modules are included
in the Python standard library.

Execute the corresponding benchmarking scripts
available in the repository.

The recorded execution times can subsequently be
used to calculate the computational overhead of
individual cryptographic operations and protocol phases.

## 8. Experimental Evaluation Metrics

The heterogeneous experimental configuration provides
a common evaluation environment for assessing:

| Metric | Description |
|---|---|
| Computational cost | Execution time of cryptographic operations |
| Communication cost | Size of exchanged protocol messages |
| Authentication latency | Time required to complete authentication |
| Protocol overhead | Processing and communication overhead |
| Deployment feasibility | Suitability for heterogeneous and resource-constrained devices |

For comparative evaluation, consistent hardware platforms,
cryptographic parameters, measurement procedures, and
communication-cost accounting should be maintained.

Computational benchmarking and end-to-end communication
measurements should be distinguished when reporting
experimental results.

## 9. Experimental Reproducibility

The provided implementation and experimental configuration
are intended to facilitate independent reproduction and
verification of the computational performance evaluation.

For consistent benchmarking:

- Use the specified hardware and software configurations.
- Maintain identical cryptographic parameters.
- Exclude warm-up iterations from reported measurements.
- Apply consistent timing and measurement procedures.
- Record individual execution times for statistical analysis.
- Use equivalent measurement conditions for competing protocols.
- Document LoRa configuration and emulated network conditions
  when evaluating communication performance.

Execution times may vary depending on hardware configuration,
processor frequency, operating-system scheduling, software
versions, and communication conditions.

## 10. Repository Resources

| Resource | Description |
|---|---|
| README.md | Experimental setup and implementation documentation |
| Experimental testbed schematic | Hardware and communication architecture |
| ESP32 benchmark archive | Complete ESP32 implementation and build files |
| mergedbinary.bin | Precompiled ESP32 firmware |

### Release Downloads

The complete ESP32 benchmarking project can be downloaded
from the following release:

[LoRaShield-PQ Experimental Implementation v1.0.0](../../releases/tag/v1.0.0)
