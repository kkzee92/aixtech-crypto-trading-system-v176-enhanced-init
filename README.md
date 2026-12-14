# AIxTech Crypto Trading System v176-Enhanced

> Enhanced paper-only automated cryptocurrency trading information system with advanced multi-factor adaptive strategies per asset class (incl. refined TSI proxy, Coppock Curve proxy, enhanced multi-window regime detection with adaptive thresholds, improved entropy anomaly), advanced anomaly detection, and strengthened zero-trust cyber and data security architecture. Research and educational purposes only. Builds on v175 and prior + agent harness patterns from zeekiankok92.

**Disclaimer:** No live order execution, no withdrawal permissions, no financial advice. Cryptocurrency trading involves substantial risk of loss. This is a paper-only information and signal system.

## Overview
Further enhancements over v175:

- Refined asset-class strategies with improved adaptive weighting based on regime (multi-window consensus + adaptive vol thresholds)
- Added Coppock Curve proxy for long-term momentum confirmation alongside enhanced TSI
- Enhanced regime detection with multi-window (short/medium/long) agreement and adaptive thresholds
- Advanced risk gates with expanded anomaly vetoes including entropy, TSI, and Coppock extremes
- Strengthened zero-trust security: further expanded secret redaction (more exchange/cloud patterns), improved HMAC-signed Merkle audit logs with sequence integrity, basic key rotation stubs
- Support for more asset classes: major, mid_alt, small_alt, large_alt, defi, stable, high_vol, perp, yield, options_proxy, meme, layer1, layer2
- Synthetic data mode by default for CI and safe development

## Quick Start
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src python -m crypto_trading demo
PYTHONPATH=src python -m crypto_trading demo --asset-class defi
PYTHONPATH=src python -m crypto_trading demo --asset-class perp
PYTHONPATH=src python -m crypto_trading demo --asset-class layer2
```

## Architecture
See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Strategies
See [docs/trading-strategies.md](docs/trading-strategies.md).

## Security
See [SECURITY.md](SECURITY.md).

## Licence
MIT
