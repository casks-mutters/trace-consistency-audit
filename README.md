# Trace Consistency Audit

Compare Ethereum transaction execution traces across multiple RPC endpoints.
This helps detect inconsistent clients, faulty RPC layers, and malicious gateways.

---

## Features

- Fetches execution trace via `debug_traceTransaction` with `callTracer`.
- Compares the trace objects structurally.
- Hash-commits both traces (Keccak) to verify mismatches.
- Works across any EVM network (Mainnet, L2s, non-L1s).
- Designed for forensic soundness and RPC reliability testing.

---

## Installation

1. Install Python 3.9+
2. Install dependencies:
   pip install web3

---

## Usage

  python trace_audit.py <txhash> <rpcA> <rpcB>

Example:

  python trace_audit.py 0x5ef…b1c https://rpc.flashbots.net https://mainnet.infura.io/v3/KEY

---

## Output

- **"Traces match"** → both RPC providers return identical execution traces.
- **"Trace divergence detected"** → prints two Keccak commitments of both structures.
  You can verify them independently.

---

## Notes

- Some RPC providers disable `debug_traceTransaction`.
- Some L2s (e.g., Optimism) format traces differently; comparison still works.
- For deeper analysis, replace `callTracer` with:
  - `prestateTracer`
  - `fourByteTracer`
  - custom JS tracers
