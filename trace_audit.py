#!/usr/bin/env python3
import os, sys, time, json
from web3 import Web3

def connect(url: str) -> Web3:
    w3 = Web3(Web3.HTTPProvider(url, request_kwargs={"timeout": 20}))
    if not w3.is_connected():
        print(f"❌ Failed to connect: {url}")
        sys.exit(1)
    return w3

def get_trace(w3, txhash: str):
    try:
        return w3.provider.make_request(
            "debug_traceTransaction",
            [txhash, {"tracer": "callTracer"}]
        )["result"]
    except Exception as e:
        return {"error": str(e)}

def root(obj) -> str:
    return "0x" + Web3.keccak(json.dumps(obj, sort_keys=True).encode()).hex()

def compare(tr_a, tr_b):
    if tr_a == tr_b:
        return True, None
    return False, {
        "hashA": root(tr_a),
        "hashB": root(tr_b),
    }

def main():
    if len(sys.argv) < 4:
        print("Usage: python trace_audit.py <txhash> <rpcA> <rpcB>")
        sys.exit(1)

    txh, rpcA, rpcB = sys.argv[1], sys.argv[2], sys.argv[3]

    if not txh.startswith("0x") or len(txh) != 66:
        print("❌ Invalid transaction hash.")
        sys.exit(2)

    wA, wB = connect(rpcA), connect(rpcB)

    print(f"🔍 Fetching traces…")
    t0 = time.monotonic()
    trA, trB = get_trace(wA, txh), get_trace(wB, txh)
    if trA.get("error","").lower().find("does not exist") != -1:
    print("⚠️ RPC A does not support debug_traceTransaction.")
    if trB.get("error","").lower().find("does not exist") != -1:
    print("⚠️ RPC B does not support debug_traceTransaction.")

    ok, diff = compare(trA, trB)

    if ok:
        print("✅ Traces match exactly across providers.")
    else:
        print("❌ Trace divergence detected!")
        print(json.dumps(diff, indent=2))

    print(f"⏱️ Elapsed: {time.monotonic() - t0:.2f}s")

if __name__ == "__main__":
    main()
