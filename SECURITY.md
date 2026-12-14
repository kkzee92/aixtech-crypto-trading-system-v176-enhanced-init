# Security Policy

This is a paper-only research and educational system. No live trading, no fund withdrawals, no production use.

## Reporting
If you discover a security issue in the code (e.g., secret leakage patterns, validation gaps), please open an issue or contact the maintainer.

## Zero-Trust Principles Applied
- Environment variables only for any secrets (never commit)
- Comprehensive secret redaction in logs (expanded patterns including additional exchange, cloud, and wallet keys)
- HMAC-signed audit logs with Merkle root, sequence integrity, and verification
- Input validation and OHLC sanity checks
- Rate limiting and circuit breakers
- Synthetic data default for safe development
- Basic secret scanning utilities
- Entropy, multi-stat, and momentum extreme anomaly considerations in strategies
- Stub for key rotation in audit logs

See `src/crypto_trading/security.py` and `docs/ARCHITECTURE.md` for details.
