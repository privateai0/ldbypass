# Changelog

## 2026-12-16

### macOS `3.0.4` (Universal)
- Shipped universal binary (`arm64` + `x86_64`) for Apple Silicon and Intel Macs on macOS 14+.
- Signed with Apple Developer ID, notarized, and stapled.
- Verified with LockDown Browser `2.1.6.2`.
- Added adaptive license heartbeat (5 min active, 15 sec fast-poll after opening checkout), recoverable browser sign-in with Retry button, offline grace on transient network/server errors, and atomic installer replacement.

### Windows `3.0.12` (x64)
- Fixed instant post-payment activation when pressing `Ctrl+Alt+L` or `Ctrl+Shift+B`.
- Fixed browser activation flow so signup, email verification, and login preserve device activation context cleanly.
- Added automatic system proxy detection (`WINHTTP_ACCESS_TYPE_AUTOMATIC_PROXY`), `Add time / Upgrade` in the tray menu, WebView2 init retry, and lossless telemetry queue.

### Platform and reseller program
- Launched the 30% recurring Reseller / Affiliate Program ([ldbypass.com/partners](https://ldbypass.com/partners)) with USDT and USDC payouts and automatic `FRIEND10` buyer discount.
