from __future__ import annotations
from flask import Flask, jsonify, request
from blockchain import Blockchain
import argparse
from collections import defaultdict

app = Flask(__name__)
bc = Blockchain(difficulty=4)

candidates: set[str] = set()
has_voted_cache: set[str] = set()

@app.post("/candidates")
def add_candidate():
    data = request.get_json(force=True)
    name = data.get("name")
    if not name:
        return jsonify({"error": "name is required"}), 400
    candidates.add(name)
    return jsonify({"message": "candidate added", "candidates": list(candidates)}), 201

@app.get("/candidates")
def list_candidates():
    return jsonify(sorted(list(candidates))), 200

@app.post("/vote")
def vote():
    data = request.get_json(force=True)
    voter_id = data.get("voter_id")
    candidate = data.get("candidate")
    if not voter_id or not candidate:
        return jsonify({"error": "voter_id and candidate are required"}), 400
    if candidate not in candidates:
        return jsonify({"error": "unknown candidate"}), 400
    if voter_id in has_voted_cache:
        return jsonify({"error": "duplicate vote"}), 409

    tx = {"type": "vote", "voter_id": voter_id, "candidate": candidate}
    bc.unconfirmed_transactions.append(tx)
    has_voted_cache.add(voter_id)
    return jsonify({"message": "vote accepted and queued"}), 201

@app.get("/mine")
def mine():
    block = bc.mine(reward_address="election-commission")
    if not block:
        return jsonify({"message": "no votes to mine"}), 200
    return jsonify({"message": "block mined", "block": block.__dict__}), 200

@app.get("/tally")
def tally():
    counts = defaultdict(int)
    for block in bc.chain:
        for tx in block.transactions:
            if tx.get("type") == "vote":
                counts[tx["candidate"]] += 1
    return jsonify(counts), 200

@app.get("/chain")
def chain():
    return jsonify({
        "length": len(bc.chain),
        "chain": [b.__dict__ for b in bc.chain]
    }), 200

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=6000)
    args = parser.parse_args()
    app.run(host="0.0.0.0", port=args.port)
