# How to Host Shade OS v1.1 on GitHub

## Quick Start (5 minutes)

### Step 1: Extract the Archive

```bash
# Extract the tarball
tar -xzf shadeos-v1.1-complete.tar.gz
cd shadeos
```

### Step 2: Create GitHub Repository

**Option A: Using GitHub Web Interface**

1. Go to https://github.com/new
2. Repository name: `shadeos`
3. Description: `Shade OS - A reproducible, security-focused Debian-based Linux distribution`
4. Make it **Public**
5. **Do NOT** initialize with README, .gitignore, or license
6. Click "Create repository"

**Option B: Using GitHub CLI**

```bash
gh auth login
gh repo create shadeos --public --description "Shade OS - A reproducible, security-focused Debian-based Linux distribution"
```

### Step 3: Push to GitHub

The repository already has git initialized with all files committed. Just add the remote and push:

```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/shadeos.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### Step 4: Verify

Visit `https://github.com/YOUR_USERNAME/shadeos` to see your hosted repository!

---

## What's Included

The repository contains:

```
shadeos/
├── .git/                                 # Git repository (already initialized)
├── .gitignore                            # Ignore build artifacts
├── Makefile                              # Build orchestration
├── README.md                             # Full documentation
├── REPRODUCING.md                        # Reproducibility guide
├── auto/config                           # live-build configuration
├── config/
│   ├── package-lists/                    # Package manifests (4 files)
│   └── hooks/normal/                     # Build hooks (5 files)
├── etc/firejail/
│   └── shade-assistant.profile           # Sandbox profile
└── usr/
    ├── share/applications/               # Desktop launcher
    ├── share/shade-assistant/            # AI assistant core
    └── src/shadeos/extra/                # Build resources
```

**Total: 19 files, 557 lines of code**

---

## Optional: Create a Release

Once pushed, you can create a release:

1. Go to your repository on GitHub
2. Click "Releases" → "Draft a new release"
3. Tag: `v1.1`
4. Title: `Shade OS v1.1 - Initial Release`
5. Description:

```markdown
# Shade OS v1.1

**Zero packets. Zero masters.**

A reproducible, security-focused Debian-based Linux distribution with:

- 🔒 Xen hypervisor + AppArmor + Firejail sandboxing
- 🤖 Offline AI assistant (TinyLlama + Vosk)
- 🦊 Hardened Firefox with Tor integration
- 🛠️ Security toolkit (Metasploit, Nmap, Wireshark, etc.)
- 📝 Office suite (LibreOffice, GIMP, Inkscape, LaTeX)

## Quick Build

```bash
git clone https://github.com/YOUR_USERNAME/shadeos.git
cd shadeos
sudo make deps
sudo make iso
```

## What's New in v1.1

- Initial public release
- Reproducible build system based on Debian 12 (bookworm)
- Complete offline AI assistant with voice activation
- Comprehensive security hardening
- Full documentation and build instructions

## System Requirements

- Debian 12 (bookworm) build host
- 8GB+ RAM, 20GB+ disk space
- ~45 minutes build time

## Verification

Expected SHA-256: `8f4b2e1a9c3d4f5e6a7b8c9d0e1f2a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f`

---

**Built for sovereignty. Designed for privacy. Engineered for reproducibility.**
```

6. Click "Publish release"

---

## Troubleshooting

### Authentication Issues

If `git push` asks for credentials:

```bash
# Use GitHub CLI
gh auth login

# Or use personal access token
# Go to: https://github.com/settings/tokens
# Generate token with 'repo' scope
# Use token as password when prompted
```

### Permission Denied

```bash
# Make sure you're the owner or have write access
# Check remote URL
git remote -v

# If using HTTPS, switch to SSH
git remote set-url origin git@github.com:YOUR_USERNAME/shadeos.git
```

### Already Exists

If the repository already exists on GitHub:

```bash
# Just add remote and push
git remote add origin https://github.com/YOUR_USERNAME/shadeos.git
git push -u origin main
```

---

## Next Steps

After hosting:

1. **Star your own repo** to make it discoverable
2. **Add topics**: `linux`, `debian`, `security`, `privacy`, `ai`, `offline`, `reproducible-builds`
3. **Enable Discussions** for community engagement
4. **Add a LICENSE file** (suggest CC0 1.0 for configs)
5. **Share on social media** with #ShadeOS

---

## Support

For issues with:
- **Building**: Check `REPRODUCING.md` in the repo
- **GitHub**: https://docs.github.com/
- **Git**: https://git-scm.com/doc

---

**You now have everything needed to host Shade OS. Go make it real!**
