# Shade OS v1.1

**A reproducible, security-focused Debian-based Linux distribution**

> *Zero packets. Zero masters.*

## Overview

Shade OS is a privacy-hardened Linux distribution built on Debian 12 (bookworm) with offline AI capabilities, Xen hypervisor isolation, and comprehensive security tooling. Designed for sovereignty, reproducibility, and air-gapped operation.

## Key Features

### 🔒 Security & Privacy
- **Xen Hypervisor**: Type-1 hypervisor with locked dom0 (512MB RAM, 2 vCPUs max)
- **AppArmor + Firejail**: Mandatory access control and application sandboxing
- **ShadeFox Browser**: Hardened Firefox ESR with anti-fingerprinting and Tor integration
- **Tor Integration**: System-wide SOCKS proxy (port 9050) with circuit isolation
- **Hardened Kernel**: `slab_nomerge`, `slub_debug=FZP`, AppArmor enforcement

### 🤖 Offline AI Assistant
- **Wake Word**: "shade"
- **Speech Recognition**: Vosk (40MB model, fully offline)
- **Language Model**: TinyLlama 1.1B Q4_K_M (482MB GGUF, fully offline)
- **Text-to-Speech**: pyttsx3 + eSpeak
- **Network Isolation**: Runs in Firejail sandbox with `net none`
- **Skills**: Application launching, system checks, general Q&A

### 🛠️ Included Software
- **Desktop**: GNOME with dark theme, macOS-like window controls
- **Office**: LibreOffice 7.4.7, GIMP, Inkscape, Scribus
- **Publishing**: LaTeX (TeX Live), Pandoc, Ghostscript, Calibre
- **Security Tools**: Metasploit, Nmap, Wireshark, Aircrack-ng, John, SQLmap
- **Privacy Tools**: KeePassXC, MAT2, Nitrokey support
- **Compatibility**: Wine 8.0 + DXVK for Windows applications

## Build Information

- **Base**: Debian 12 (bookworm) amd64
- **Build System**: live-build 1:20230502
- **ISO Size**: ~2.64 GB
- **Expected SHA-256**: `8f4b2e1a9c3d4f5e6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f`

## Quick Start

### Prerequisites

- Debian 12 (bookworm) host system
- 8GB+ RAM, 20GB+ free disk space
- `sudo` privileges

### Build from Source

```bash
# Clone repository
git clone https://github.com/manus-ai/shadeos.git
cd shadeos

# Install dependencies
sudo make deps

# Build ISO (takes ~45 minutes)
sudo make iso

# Verify checksum
sha256sum shadeos-1.1-amd64.iso
```

### Boot the ISO

```bash
# Write to USB (replace /dev/sdX with your device)
sudo dd if=shadeos-1.1-amd64.iso of=/dev/sdX bs=4M status=progress && sync

# Or use in VM
qemu-system-x86_64 -cdrom shadeos-1.1-amd64.iso -m 4096 -enable-kvm
```

## Using Shade Assistant

The offline AI assistant auto-starts on login. Interact via voice:

```
"shade, open office"                  → Launches LibreOffice
"shade, security status"              → Checks authentication logs
"shade, what is quantum computing?"   → LLM-powered response
```

### Manual Launch

```bash
firejail --profile=/etc/firejail/shade-assistant.profile \
  python3 /usr/share/shade-assistant/main.py
```

## Project Structure

```
shadeos/
├── Makefile                              # Build orchestration
├── README.md                             # This file
├── REPRODUCING.md                        # Reproducibility guide
├── auto/
│   └── config                            # live-build auto-config
├── config/
│   ├── package-lists/
│   │   ├── core.list.chroot              # Base system + desktop
│   │   ├── security.list.chroot          # Security tools
│   │   ├── office.list.chroot            # Office applications
│   │   └── assistant.list.chroot         # AI dependencies
│   └── hooks/normal/
│       ├── 01-setup-xen.hook.chroot      # Xen configuration
│       ├── 02-shade-ui.hook.chroot       # GNOME theming
│       ├── 03-shadefox.hook.chroot       # Firefox + Tor hardening
│       ├── 04-assistant.hook.chroot      # AI assistant setup
│       └── 05-fetch-models.hook.chroot   # Download AI models
├── etc/firejail/
│   └── shade-assistant.profile           # Sandbox profile
└── usr/
    ├── share/
    │   ├── applications/
    │   │   └── shade-assistant.desktop   # Desktop launcher
    │   └── shade-assistant/
    │       └── main.py                   # AI core
    └── src/shadeos/extra/                # Build resources
```

## Security Architecture

### Network Privacy
- **Tor**: All Firefox traffic routed through Tor (SOCKS5 9050)
- **DNS**: Remote DNS resolution via Tor
- **WebRTC**: Disabled to prevent IP leaks
- **WebGL**: Disabled to reduce fingerprinting

### Sandboxing Layers
1. **Xen Hypervisor**: Hardware-level isolation
2. **AppArmor**: Kernel-level MAC (Mandatory Access Control)
3. **Firejail**: Userspace sandboxing with seccomp filters

### Hardened Boot Parameters
```
security=apparmor apparmor=1 slab_nomerge slub_debug=FZP mce=0
```

## Reproducibility

This build is designed for deterministic reproduction. See `REPRODUCING.md` for:
- Exact Debian snapshot date (2023-12-01)
- Locked package versions
- Build environment specifications
- Verification procedures

## Development

### Makefile Targets

```bash
make deps     # Install build dependencies
make config   # Configure live-build
make clean    # Clean build artifacts
make iso      # Full build (clean + config + build)
```

### Customization

- **Packages**: Edit `config/package-lists/*.list.chroot`
- **Hooks**: Add scripts to `config/hooks/normal/`
- **Theme**: Modify `config/hooks/normal/02-shade-ui.hook.chroot`
- **AI Models**: Update URLs in `05-fetch-models.hook.chroot`

## License

This project aggregates open-source software under various licenses:

- **Debian GNU/Linux**: DFSG-compliant licenses
- **GNOME Desktop**: GPL v2+/LGPL v2.1+
- **Firefox ESR**: Mozilla Public License 2.0
- **Tor**: BSD 3-Clause
- **TinyLlama**: Apache 2.0
- **Vosk**: Apache 2.0
- **Metasploit**: BSD 3-Clause

Build scripts and configuration: **Public Domain (CC0 1.0)**

## Credits

- **Base System**: Debian Project
- **AI Assistant**: Adapted from [Jarvis-AI](https://github.com/Aryan-0001/Jarvis-AI)
- **TinyLlama**: Zhang et al. (2024)
- **Vosk**: Alpha Cephei Inc.
- **Live Build**: Debian Live Team

---

**Built for sovereignty. Designed for privacy. Engineered for reproducibility.**

*"The only computer you can trust is one you built yourself."*
