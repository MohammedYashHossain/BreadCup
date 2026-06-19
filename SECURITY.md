# Security

BreadCup does not require API keys or private credentials for the default local setup. The included market data is sampled locally and the app does not place trades or connect to a brokerage.

Do not commit real credentials, private keys, `.env` files, database snapshots, or production market-data tokens. Use `.env.example` files as templates only.

If a secret is accidentally committed to a public fork, rotate the secret first, then remove it from git history.
