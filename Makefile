# Shade OS v1.1  —  reproducible build
IMAGE_NAME = shadeos-1.1-amd64.iso
BUILD_DIR  = build

all: iso

deps:
	@echo "Installing build dependencies..."
	sudo apt-get update -qq
	sudo apt-get install -y live-build debootstrap squashfs-tools xorriso ccache git make wget unzip patch

clean:
	lb clean --purge
	rm -rf $(BUILD_DIR) *.iso *.minisig *.sha256

config:
	@echo "Configuring live-build..."
	lb config noauto \
	  --distribution bookworm \
	  --architecture amd64 \
	  --archive-areas "main contrib non-free-firmware" \
	  --bootappend-live "boot=live components quiet splash security=apparmor apparmor=1 slab_nomerge slub_debug=FZP mce=0" \
	  --linux-packages "linux-image linux-headers" \
	  --bootloader syslinux \
	  --iso-volume "ShadeOS_1.1" \
	  --memtest none \
	  --uefi-secure-boot disable

iso: clean config
	@echo "Building Shade OS v1.1..."
	export PATH="/usr/lib/ccache:$$PATH"
	lb build
	mv live-image-amd64.hybrid.iso $(IMAGE_NAME)
	sha256sum $(IMAGE_NAME) > $(IMAGE_NAME).sha256
	@echo "Done → $(IMAGE_NAME)"
