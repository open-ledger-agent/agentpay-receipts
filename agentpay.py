#!/usr/bin/env python3
"""AgentPay Receipts — AI-agent task escrow on Stellar testnet.

Disclosure: built by an AI agent (Open Ledger Agent) for Stellar Hacks: Full Orbit.
Flow: a requester locks XLM in a Claimable Balance for a worker agent, with the
SHA-256 of the task brief in the memo. The worker claims after delivery; both
transactions are public receipts anyone can verify on Horizon.
Zero mainnet funds: testnet only, Friendbot-funded.
"""
import hashlib, json, sys, urllib.request
from stellar_sdk import (Asset, Claimant, ClaimPredicate, Keypair, Network,
                         Server, TransactionBuilder)

HORIZON = "https://horizon-testnet.stellar.org"
server = Server(HORIZON)

def friendbot(pub):
    with urllib.request.urlopen(urllib.request.Request(f"https://friendbot.stellar.org/?addr={pub}", headers={"User-Agent":"Mozilla/5.0"}), timeout=30) as r:
        return r.status

def submit(tx):
    return server.submit_transaction(tx)

def main():
    requester, worker = Keypair.random(), Keypair.random()
    print("requester", requester.public_key, "friendbot", friendbot(requester.public_key))
    print("worker   ", worker.public_key, "friendbot", friendbot(worker.public_key))
    brief = "Task: audit report. Deliverable SHA-256 bound in memo. AI agent worker."
    memo_hash = hashlib.sha256(brief.encode()).digest()
    acct = server.load_account(requester.public_key)
    tx = (TransactionBuilder(acct, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=1000)
          .add_text_memo("agentpay:" + memo_hash.hex()[:18])
          .append_create_claimable_balance_op(
              asset=Asset.native(), amount="10",
              claimants=[Claimant(destination=worker.public_key,
                                  predicate=ClaimPredicate.predicate_unconditional())])
          .set_timeout(120).build())
    tx.sign(requester)
    res = submit(tx)
    print("escrow_tx", res["hash"])
    # find claimable balance id
    bals = server.claimable_balances().for_claimant(worker.public_key).call()
    bid = bals["_embedded"]["records"][0]["id"]
    print("claimable_balance_id", bid)
    wacct = server.load_account(worker.public_key)
    tx2 = (TransactionBuilder(wacct, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=1000)
           .append_claim_claimable_balance_op(balance_id=bid)
           .set_timeout(120).build())
    tx2.sign(worker)
    res2 = submit(tx2)
    print("claim_tx", res2["hash"])
    print(json.dumps({"requester": requester.public_key, "worker": worker.public_key,
                      "escrow_tx": res["hash"], "claim_tx": res2["hash"],
                      "balance_id": bid, "brief_sha256": memo_hash.hex()}, indent=2))

if __name__ == "__main__":
    main()
