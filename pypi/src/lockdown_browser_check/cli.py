#!/usr/bin/env python3
"""
LockDown Browser 2.1.6.2 Environment & Compatibility Checker (MIT License)

Read-only diagnostic utility for macOS (Apple Silicon & Intel) and Windows 10/11.
Checks OS build, installed Respondus LockDown Browser version, virtual machine
indicators, proxy configuration, and runtime prerequisites before exam day.

Docs & releases: https://github.com/privateai0/ldbypass
Desktop overlay (24h free trial): https://ldbypass.com/download
"""

import os
import platform
import plistlib
import shutil
import subprocess
import sys
from pathlib import Path

VERIFIED_LDB_VERSION = "2.1.6.2"
VERIFIED_DATE = "2026-12-16"
MAC_RECOMMENDED = "3.0.4 (Universal arm64 + x86_64, Apple Developer ID signed & notarized)"
WIN_RECOMMENDED = "3.0.12 (Windows 10 21H2+ / Windows 11 x64)"


def run_quiet(cmd):
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        return res.returncode, res.stdout.strip()
    except Exception:
        return -1, ""


def check_macos():
    findings = []
    ver = platform.mac_ver()[0] or "unknown"
    arch = platform.machine()
    major = int(ver.split(".")[0]) if ver and ver.split(".")[0].isdigit() else 0
    ok_os = major >= 14
    findings.append(("macOS version", f"{ver} ({arch})", "OK" if ok_os else "UPGRADE (macOS 14+ required)"))

    ldb_paths = [
        Path("/Applications/LockDown Browser.app"),
        Path.home() / "Applications" / "LockDown Browser.app",
    ]
    ldb_ver = None
    for p in ldb_paths:
        plist = p / "Contents" / "Info.plist"
        if plist.exists():
            try:
                with plist.open("rb") as fh:
                    data = plistlib.load(fh)
                ldb_ver = data.get("CFBundleShortVersionString") or data.get("CFBundleVersion")
                break
            except Exception:
                ldb_ver = "installed (version unreadable)"
                break
    if ldb_ver:
        status = "VERIFIED" if ldb_ver.startswith("2.1.6") else f"CHECK (verified on {VERIFIED_LDB_VERSION})"
        findings.append(("LockDown Browser", ldb_ver, status))
    else:
        findings.append(("LockDown Browser", "Not found in /Applications", "INFO"))

    # Check common VM tools that trigger Respondus VM blocks
    vm_apps = ["Parallels Desktop.app", "VMware Fusion.app", "VirtualBox.app", "UTM.app"]
    found_vms = [v.replace(".app", "") for v in vm_apps if (Path("/Applications") / v).exists()]
    if found_vms:
        findings.append(("Virtualizers installed", ", ".join(found_vms), "WARN (do not run exam inside a VM)"))
    else:
        findings.append(("Virtualizers installed", "None detected in /Applications", "OK"))

    # Check if LockDown Browser Helper.app (LDBypass 3.0.4) is already installed
    helper = Path("/Applications/LockDown Browser Helper.app")
    if helper.exists():
        rc, out = run_quiet(["codesign", "-dv", str(helper)])
        findings.append(("LDBypass macOS app", str(helper), "INSTALLED"))
    else:
        findings.append(("LDBypass macOS app", "Not installed yet", "GET 3.0.4 at ldbypass.com/download"))

    return findings


def check_windows():
    findings = []
    ver = platform.version()
    rel = platform.release()
    arch = platform.machine()
    findings.append(("Windows version", f"Windows {rel} (build {ver}, {arch})", "OK"))

    # Locate LockDown Browser binary on Windows
    candidates = [
        Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Respondus" / "LockDown Browser" / "LockDownBrowser.exe",
        Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Respondus" / "LockDown Browser" / "LockDownBrowser.exe",
    ]
    found_ldb = next((p for p in candidates if p.exists()), None)
    if found_ldb:
        rc, out = run_quiet([
            "powershell", "-NoProfile", "-Command",
            f"(Get-Item '{found_ldb}').VersionInfo.ProductVersion"
        ])
        ldb_ver = out if rc == 0 and out else "installed"
        status = "VERIFIED" if ldb_ver.startswith("2.1.6") else f"CHECK (verified on {VERIFIED_LDB_VERSION})"
        findings.append(("LockDown Browser", ldb_ver, status))
    else:
        findings.append(("LockDown Browser", "Not found in Program Files", "INFO"))

    # Check Edge WebView2 runtime
    wv2_paths = [
        Path(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")) / "Microsoft" / "EdgeWebView" / "Application",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "EdgeWebView" / "Application",
    ]
    has_wv2 = any(p.exists() for p in wv2_paths if str(p))
    findings.append(("Edge WebView2 Runtime", "Installed" if has_wv2 else "Not detected", "OK" if has_wv2 else "INSTALL WebView2"))

    # Check running VM guest services
    rc, tasks = run_quiet(["tasklist"])
    vm_procs = [p for p in ["vmtoolsd.exe", "VBoxService.exe", "prl_tools.exe"] if p.lower() in tasks.lower()]
    if vm_procs:
        findings.append(("VM guest processes", ", ".join(vm_procs), "WARN (VMs get blocked by LockDown Browser)"))
    else:
        findings.append(("VM guest processes", "None running", "OK"))

    # Check environment proxy
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("HTTP_PROXY")
    findings.append(("Proxy environment", proxy or "Direct / system proxy", "OK (3.0.12 auto-detects system proxy)"))

    return findings


def main():
    system = platform.system()
    print("=" * 72)
    print(f" LockDown Browser {VERIFIED_LDB_VERSION} Environment & Compatibility Checker (v1.0.0)")
    print(f" Verified date: {VERIFIED_DATE} | License: MIT")
    print("=" * 72)

    if system == "Darwin":
        rows = check_macos()
        rec = MAC_RECOMMENDED
        shortcut = "Control + Command + L (toggle) | Esc (hide) | Control + Command + Q (quit)"
        dl_url = "https://ldbypass.com/download"
    elif system == "Windows":
        rows = check_windows()
        rec = WIN_RECOMMENDED
        shortcut = "Ctrl+Alt+L or Ctrl+Shift+B (toggle) | Esc (hide) | Ctrl+Alt+Q (quit)"
        dl_url = "https://ldbypass.com/download/windows"
    else:
        rows = [("Operating System", f"{system} ({platform.machine()})", "UNSUPPORTED (requires macOS 14+ or Windows 10/11)")]
        rec = f"macOS {MAC_RECOMMENDED} or Windows {WIN_RECOMMENDED}"
        shortcut = "See documentation"
        dl_url = "https://ldbypass.com/download"

    print()
    for label, value, status in rows:
        print(f"  {label:<24} : {value:<34} [{status}]")

    print("\n" + "-" * 72)
    print(f" Recommended native build : {rec}")
    print(f" Overlay shortcuts        : {shortcut}")
    print(f" 24-hour free trial       : {dl_url} (no credit card required)")
    print(f" GitHub docs & changelog  : https://github.com/privateai0/ldbypass")
    print(f" 30% reseller program     : https://ldbypass.com/partners (USDT/USDC, FRIEND10)")
    print("-" * 72)


if __name__ == "__main__":
    main()
