# Blockchain-based Voting System (Flask)

A lightweight voting app where each vote is stored as a blockchain transaction.

## Features
- Register candidates
- Cast votes (one JSON vote per request)
- Prevent duplicate voting by `voter_id` (within current mempool)
- Mine votes into blocks
- View tallies & chain
- Basic in-memory 'has voted' cache

> This demo is for learning only and not production-secure.

## Endpoints
- `POST /candidates` : add a candidate (body: { "name": "Alice" })
- `GET /candidates` : list candidates
- `POST /vote` : cast vote (body: { "voter_id": "id123", "candidate": "Alice" })
- `GET /mine` : mine votes into a block (includes reward txn)
- `GET /tally` : current tally from chain
- `GET /chain` : full chain

## Quick Start
```bash
pip install -r requirements.txt
python app.py --port 6000
```
Then vote:
```bash
curl -X POST http://localhost:6000/candidates -H "Content-Type: application/json" -d '{"name":"Alice"}'
curl -X POST http://localhost:6000/vote -H "Content-Type: application/json" -d '{"voter_id":"v1","candidate":"Alice"}'
curl http://localhost:6000/mine
curl http://localhost:6000/tally
```
