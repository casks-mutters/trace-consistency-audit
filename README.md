# trace-consistency-audit
A minimal tool that compares execution traces of a transaction across multiple RPC providers, detecting inconsistencies in:  internal calls  gas consumption  touched addresses  logs  return data  state-changing vs non-state-changing behaviors  This exposes RPC divergence bugs, malicious endpoints, and consensus-layer inconsistencies.
