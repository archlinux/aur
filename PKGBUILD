# Maintainer: krovyoll <krovyoll@gmail.com>
#
# KhellyOS Control Center (CachyOS edition) - system settings in one place, the
# administrator's companion to KDE System Settings on CachyOS / Arch Linux (systemd).
# The same Control Center that ships on the KhellyOS ISO (build-khellyos-cachyos-iso.sh).
#
#   Welcome         welcome page at login (untick "Show when I log in" to turn it off)
#   Services        systemd services, firewall (firewalld), AppArmor, remote access
#                   (SSH, RDP / xrdp + KRdp, VNC), Samba shares, local DNS and PTR records
#   Users & groups  users, groups, desktop configuration (konsave: save, share and give
#                   the Plasma desktop to new users)
#   System          drivers and NVIDIA, kernels (incl. the CachyOS anti-cheat kernel), boot
#                   loader, default shell, snapshots / backup / recovery, boot check, file
#                   system check, memory and swap (zram), USB security (usbguard), hardening,
#                   printing, hardware, CPU scheduler (sched-ext / scx)
#   Install & update  updates (pacman, AUR, Flatpak, Cachy-Update), software, gaming set,
#                   mirrors, keyrings, Flatpak permissions
#   Info            about this OS
#
# It asks for the administrator password once (polkit) and then runs as root in the
# user's session with the user's KDE look; changes go through /usr/lib/khellyos/cc-helper.
# Pages whose tools are missing say so and offer to install them (see optdepends).
#
# The sources are templates: @ID@, @NAME@ and @URL@ are filled in from _id, _name and _url
# below, so the same PKGBUILD builds the Control Center under another distribution name.

_id=khellyos
_name=KhellyOS
_url=https://cachyos.org/

pkgname=khellyos-control-center
pkgver=2026.12.06
pkgrel=1
pkgdesc="KhellyOS Control Center for CachyOS / Arch: services, firewall, AppArmor, remote access, Samba, users, drivers, kernels, boot loader, snapshots, backup, swap, USB security, hardening, updates"
arch=(any)
url="$_url"
license=(MIT)
depends=(bash python python-pyqt6 polkit pciutils util-linux pacman-contrib networkmanager)
optdepends=('konsave: Desktop configuration (save, share and use the Plasma desktop for new users)'
            'scx-manager: CPU scheduler page (CachyOS sched-ext manager)'
            'scx-scheds: sched-ext CPU schedulers'
            'firewalld: Firewall page'
            'apparmor: AppArmor page'
            'openssh: SSH remote access'
            'xrdp: RDP remote access'
            'tigervnc: VNC remote access'
            'krdp: KDE desktop sharing'
            'samba: Samba file sharing page'
            'dnsmasq: local DNS / PTR records'
            'snapper: snapshots page'
            'grub-btrfs: boot into snapshots'
            'rsync: backups'
            'usbguard: USB security page'
            'usbutils: USB devices on the hardware and USB security pages'
            'flatpak: Flatpak permissions page'
            'paru: AUR packages'
            'yay: AUR packages'
            'topgrade: update everything'
            'cachy-update: update notifier in the tray (CachyOS)'
            'rate-mirrors: fastest mirrors'
            'fwupd: firmware updates'
            'smartmontools: disk health'
            'lm_sensors: temperatures'
            'grub-customizer: boot menu editor'
            'cups: printing page'
            'zram-generator: compressed swap in RAM')
install=khellyos-control-center.install
source=(control-center.py
        cc-root
        cc-helper
        cc-helper-read
        control-center.sh
        control-center.desktop
        control-center-autostart.desktop
        controlcenter.policy
        skel-desktop.hook
        icons.tsv
        LICENSE)
sha256sums=('17b3d700d57fe8a6fe1785814a896839cfe51906ac21243508fc0b2b68a4c89f'
            '4a99862c10c0e36c5a8287316a77da26212abf32adf626029e4650df3f2de0fc'
            '9c0444bef4bb6dfbf21ec40d83f39563d3d894fbf934bc47cb699a1314d48b9f'
            '8f3c754e5f05eba5ba9f39e2bc4c0cc78db4587d474fa10405f03c6e31e6ad6c'
            '0ab823f9621b8c6e49022284e334e256d6a1c6a69f76e1d9b96ac809b62cc293'
            'a9490f573a8616821fbe55f7839f4b2c7ba50874bb616e1a58bb9778cb031c1d'
            'a5eb0869f7f6d41d2ac765812ade23f6f73fe72636912908ce97016d3993c637'
            'da531aceda58e4e12589b90266ec69c69a04cb08ae89da12f2778328b72b4441'
            'dead6528e7ae36a50ffa11fcdb519764cd70c32f38f17282a1d6c7363aeea1dc'
            '0e8ba8f462db3f33254f8f12ec7c769ff66f2bed3c73b87c144421ee426335eb'
            'd70262c4dc41029c4dac2872025893e90976580bb287eaa0e81c24da3d7c9112')

prepare() {
    # fill in the distribution name everywhere
    local f
    for f in control-center.py cc-root cc-helper cc-helper-read control-center.sh control-center.desktop \
             control-center-autostart.desktop controlcenter.policy skel-desktop.hook; do
        sed "s/@ID@/${_id}/g; s/@NAME@/${_name}/g; s|@URL@|${_url}|g" "$f" > "$f.out"
    done
}

package() {
    local lib="$pkgdir/usr/lib/${_id}" ic="$pkgdir/usr/share/icons/hicolor/scalable/apps" n svg
    install -Dm755 control-center.sh.out "$pkgdir/usr/bin/${_id}-control-center"
    install -Dm755 control-center.py.out "$lib/control-center.py"
    install -Dm755 cc-root.out "$lib/cc-root"
    install -Dm755 cc-helper.out "$lib/cc-helper"
    install -Dm755 cc-helper-read.out "$lib/cc-helper-read"
    install -Dm644 control-center.desktop.out "$pkgdir/usr/share/applications/${_id}-control-center.desktop"
    install -Dm644 control-center-autostart.desktop.out "$pkgdir/etc/xdg/autostart/${_id}-control-center.desktop"
    install -Dm644 controlcenter.policy.out "$pkgdir/usr/share/polkit-1/actions/org.${_id}.controlcenter.policy"
    # keeps a desktop saved for new users in /etc/skel when package updates rewrite it
    install -Dm644 skel-desktop.hook.out "$pkgdir/usr/share/libalpm/hooks/96-${_id}-skel-desktop.hook"
    # the app's own icons (categories, modules, the app itself): name <TAB> SVG per line
    install -d "$ic"
    while IFS=$'\t' read -r n svg; do
        [ -n "$n" ] && printf '%s\n' "$svg" > "$ic/${_id}-$n.svg"
    done < icons.tsv
    chmod 644 "$ic"/*.svg
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
