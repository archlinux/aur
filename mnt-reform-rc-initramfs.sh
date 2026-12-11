#!/bin/bash
set -euo pipefail

KVER="7.4.0-rc5-reform1"

if [[ ! -d "/usr/lib/modules/$KVER" ]]; then
  echo "==> Kernel modules directory missing for $KVER, skipping initramfs"
  exit 0
fi

echo "==> Updating module dependencies for $KVER"
/usr/bin/depmod "$KVER"

echo "==> Building initramfs for $KVER"
/usr/bin/dracut -f /boot/initramfs-linux-rc \
  --kver "$KVER" \
  --no-hostonly \
  --add "initqueue hwdb" \
  --omit "lvm network-manager network net-lib crypt dm mdraid nvdimm qemu qemu-net systemd-cryptsetup fido2 pkcs11 cifs lunmask resume virtfs virtiofs drm plymouth" \
  --add-drivers 'nvme nvme_core nvme_keyring nvme_auth'
