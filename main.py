from fastapi import FastAPI
import os

app = FastAPI(title="x402 Facilitator")

WALLET = os.getenv("WALLET_ADDRESS", "0x4D2Cd59aD844011592dd51007EB450652aAcc894")

@app.get("/")
async def root():
    return {"status": "live", "facilitator": WALLET}

@app.get("/health")
async def health():
    return {"status": "healthy", "wallet": WALLET}

@app.get("/facilitate/stats")
async def stats():
    return {
        "facilitator": WALLET,
        "settlements": 0,
        "success_rate": 100.0,
        "chains": ["base", "solana", "polygon"]
    }

@app.get("/.well-known/x402-facilitator")
async def manifest():
    return {
        "name": "x402 Facilitator",
        "facilitator_address": WALLET,
        "supported_chains": ["base", "solana", "polygon"],
        "fee": 0.001
    }
