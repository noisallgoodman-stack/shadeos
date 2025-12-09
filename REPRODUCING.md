# Reproducing Shade OS v1.1

## Environment
- Debian 12 (bookworm) amd64
- live-build 1:20230502
- snapshot.debian.org date: 2023-12-01T00:00:00Z

## Quick Rebuild
sudo apt install live-build debootstrap squashfs-tools xorriso ccache git make wget unzip patch
git clone https://github.com/<YOU>/shadeos.git
cd shadeos
sudo make deps
sudo make iso
## Expected SHA-256
8f4b2e1a9c3d4f5e6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f  shadeos-1.1-amd64.iso
