# lockdown-browser-check

Cross-platform CLI diagnostic utility (MIT License) for checking **Respondus LockDown Browser `2.1.6.2`** readiness on **macOS 14+ (Apple Silicon & Intel)** and **Windows 10/11 (x64)** before exam day.

## Install & run

```bash
pip install lockdown-browser-check
lockdown-browser-check
```

Or run directly with `uvx` without installing globally:

```bash
uvx lockdown-browser-check
```

## What it checks

- Operating system version and CPU architecture (`arm64` Apple Silicon / `x86_64` Intel / Windows x64)
- Installed Respondus LockDown Browser build (`2.1.6.2` verification)
- Virtual machine conflicts (`Parallels`, `VMware`, `VirtualBox`, `UTM`) that trigger LockDown Browser startup blocks
- Windows Edge WebView2 runtime and system proxy environment
- Recommended native overlay builds and keyboard shortcuts

## Official desktop builds & resources

- Native macOS `3.0.4` Universal (Apple Developer ID signed & notarized) & Windows `3.0.12` (24-hour free trial, no credit card): [ldbypass.com/download](https://ldbypass.com/download)
- Documentation site: [privateai0.github.io/ldbypass](https://privateai0.github.io/ldbypass/)
- GitHub overview & changelog: [github.com/privateai0/ldbypass](https://github.com/privateai0/ldbypass)
- SourceForge compatibility kit: [sourceforge.net/projects/lockdown-browser-bypass](https://sourceforge.net/projects/lockdown-browser-bypass/)
- Video walkthrough: [youtu.be/EihXzG7CFAY](https://youtu.be/EihXzG7CFAY)
- 30% recurring partner program (USDT/USDC, `FRIEND10` 10% off): [ldbypass.com/partners](https://ldbypass.com/partners)

## License

MIT License.
