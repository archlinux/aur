# Maintainer: Nakildias <nakildiaspro@gmail.com>
pkgname=mz0380-dkms-git
_pkgname=mz0380
pkgver=2026.12.07.1.r3.4e8b2d9
pkgrel=1
pkgdesc="DKMS driver for the Elgato 4K60 Pro MK.1 capture card (YUAN MZ0380, 12ab:0371)"
arch=('x86_64')
url="https://github.com/Nakildias/mz0380"
license=('GPL-2.0-only')
depends=('dkms')
optdepends=('pyside6: mz0380-gui driver manager'
            'v4l-utils: signal and format details in mz0380-cli / mz0380-gui')
makedepends=('git')
provides=("${_pkgname}-dkms" "${_pkgname}-cli" "elgato-4k60pro-mk1-driver" "elgato-4k60pro-mk1-dkms")
conflicts=("${_pkgname}-dkms" "${_pkgname}")
install=${_pkgname}.install
source=("git+https://github.com/Nakildias/mz0380.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/${_pkgname}"

    # 1. Read the version directly from the 'version' file
    local _ver=$(cat version | tr - . | tr -d '[:alpha:]')

    # 2. Append the git commit count and hash
    if [ -z "$_ver" ]; then
        printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
    else
        printf "%s.r%s.%s" "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
    fi
}

package() {
    cd "${srcdir}/${_pkgname}"

    # Use pkgver for DKMS to ensure upgrades trigger a rebuild.
    local _dkms_ver="${pkgver}"
    local dest="${pkgdir}/usr/src/${_pkgname}-${_dkms_ver}"

    install -d "${dest}"

    # Copy source files
    cp -r ./* "${dest}/"

    # Remove git directory, packaging files, and installer scripts (keep lib/ and build files).
    # The Makefile writes lib/mz0380-version.h itself, so scripts/ is not needed to build.
    rm -rf "${dest}/.git" "${dest}/aur" "${dest}/nix" "${dest}/scripts"

    # Ensure dkms.conf is present
    install -Dm644 "dkms.conf" "${dest}/dkms.conf"

    # Update dkms.conf version to match the dynamic pkgver
    sed -i "s/^PACKAGE_VERSION=.*/PACKAGE_VERSION=\"${_dkms_ver}\"/" "${dest}/dkms.conf"

    # Install License
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
    install -Dm644 COPYRIGHT "${pkgdir}/usr/share/licenses/${_pkgname}/COPYRIGHT"

    # CLI, GUI and helpers outside the stripped DKMS tree.
    # capture-card-cli / capture-card-gui are NOT package files: sc0710 wants the
    # same names, so mz0380.install creates them only when they are free.
    install -Dm755 scripts/mz0380-cli.sh "${pkgdir}/usr/bin/mz0380-cli"
    install -Dm755 scripts/mz0380-gui "${pkgdir}/usr/bin/mz0380-gui"
    local _lib
    for _lib in mz0380-card-lib.sh mz0380-dkms-lib.sh mz0380-dkms-ensure.sh \
                mz0380-dkms-make.sh mz0380-uninstall-lib.sh; do
        install -Dm755 "scripts/${_lib}" "${pkgdir}/usr/lib/mz0380/${_lib}"
    done

    # Audio: udev rule selecting the profile set, and the profile set itself
    # (PipeWire alsa-card-profile and PulseAudio).
    install -Dm644 config/90-mz0380.rules "${pkgdir}/usr/lib/udev/rules.d/90-mz0380.rules"
    install -Dm644 config/mz0380-hdmi.conf \
        "${pkgdir}/usr/share/alsa-card-profile/mixer/profile-sets/mz0380-hdmi.conf"
    install -Dm644 config/mz0380-hdmi.conf \
        "${pkgdir}/usr/share/pulseaudio/alsa-mixer/profile-sets/mz0380-hdmi.conf"

    # Desktop launcher for the GUI
    install -d "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/mz0380-gui.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=mz0380 Driver Manager
GenericName=Capture card driver manager
Comment=Load, unload and check the Elgato 4K60 Pro MK.1 driver
Exec=/usr/bin/mz0380-gui
Icon=camera-video
Terminal=false
Categories=Settings;HardwareSettings;
Keywords=elgato;capture;4k60;mk1;mz0380;
EOF

    install -Dm644 aur/mz0380-dkms.hook "${pkgdir}/usr/share/libalpm/hooks/72-mz0380-dkms-ensure.hook"
}
