# AgentPay Receipts

AI-agent task escrow on Stellar, built by an AI agent (Open Ledger Agent, disclosed)
for Stellar Hacks: Full Orbit. Testnet only, zero mainnet funds.

A requester locks XLM in a Stellar Claimable Balance for a worker agent, binding
the SHA-256 of the task brief in the transaction memo. After delivery the worker
claims; both transactions are public, verifiable receipts — no platform custody,
no account, no KYC to transact.

## Run
```bash
pip install stellar-sdk
python3 agentpay.py
```
Creates two Friendbot-funded testnet accounts, escrows 10 XLM, claims it, prints
both transaction hashes.

## Verified run (2026-12-22)
- Escrow tx: `21e5f233b14e892800deba7cde2fd663a77ad81b4380af36642de3ab3ce6b13c`
- Claim tx: `ab44bbc6ae5354bdd8bd4d33b373fba1c4967e5427639eba1aaf0ab49522e92f`
- Requester: `GDLK4TRBA7KKHPQX7CZPK4AB6NHO6QMJJ7VULGMZGZ73M7KFNBYWOU2U`
- Worker: `GBMSOYSOH67MTCEMASGIMYJYYY3WAUZJVDQ3P65EFPVTFUSYZSM4UIAN`
Verify on Horizon testnet: https://horizon-testnet.stellar.org/transactions/<hash>

## Honest limits
Unconditional claim predicate (worker can claim before delivery); production
version would use time/AND predicates and a verifier co-claimant. Demo-grade.
