# Maintainer: John Mylchreest <jmylchreest@gmail.com>
#
# AUR package: rosec-bin
#
# This PKGBUILD installs pre-built binaries from the GitHub release.
# The release workflow renders this file by substituting 0.2.2 and
# 303ad53005d6b261d2daddd08ab401bc858205fbeb9903768063a0efe136cd2c / 9b66a14a333e5b74ca14eb5c8b4f361ec35fc3571a553fad3ce361647718a74d before committing to the AUR.
#
# To build manually, replace the placeholders and run makepkg -si.

pkgname=rosec-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="Multi-provider Secret Service daemon with SSH agent, FUSE mount, and PAM unlock"
arch=('x86_64' 'aarch64')
url="https://github.com/jmylchreest/rosec"
backup=('etc/pam.d/rosec-enroll')
license=('MIT')
depends=(
    'dbus'
    'pam'
)
optdepends=(
    'libfido2: unlock vaults and offline snapshots with a USB security key'
    'fuse3: SSH key FUSE filesystem at $XDG_RUNTIME_DIR/rosec/ssh'
    'openssh: SSH agent support'
    'libnotify: desktop notifications on lock/unlock'
)
optdepends+=(
    'rosec-provider-bitwarden-pm-bin: Bitwarden Password Manager provider (sync, SSH keys)'
    'rosec-provider-bitwarden-sm-bin: Bitwarden Secrets Manager provider (sync)'
    'rosec-provider-gnome-keyring-bin: GNOME Keyring read-only provider'
    'rosec-provider-keepassxc-file-bin: KeePassXC (.kdbx file) read-only provider (experimental)'
    'rosec-provider-protonpass-bin: Proton Pass read-only provider (experimental)'
    'rosec-uhid-bin: FIDO2/WebAuthn virtual authenticator (serve passkeys to browsers)'
)
provides=("rosec=${pkgver}" 'org.freedesktop.secrets')
conflicts=('rosec')
install=rosec.install

source_x86_64=(
    "rosec-${pkgver}-x86_64.tar.gz::https://github.com/jmylchreest/rosec/releases/download/v${pkgver}/rosec-${pkgver}-x86_64-unknown-linux-gnu.tar.gz"
)
source_aarch64=(
    "rosec-${pkgver}-aarch64.tar.gz::https://github.com/jmylchreest/rosec/releases/download/v${pkgver}/rosec-${pkgver}-aarch64-unknown-linux-gnu.tar.gz"
)

sha256sums_x86_64=('303ad53005d6b261d2daddd08ab401bc858205fbeb9903768063a0efe136cd2c')
sha256sums_aarch64=('9b66a14a333e5b74ca14eb5c8b4f361ec35fc3571a553fad3ce361647718a74d')

package() {
    # The tarball unpacks to a directory named after the target triple.
    local srcdir_inner
    srcdir_inner=$(find "${srcdir}" -maxdepth 1 -type d -name '*-linux-gnu' | head -1)

    # Binaries
    install -Dm755 "${srcdir_inner}/rosecd"       "${pkgdir}/usr/bin/rosecd"
    install -Dm755 "${srcdir_inner}/rosec"        "${pkgdir}/usr/bin/rosec"
    install -Dm755 "${srcdir_inner}/rosec-prompt" "${pkgdir}/usr/bin/rosec-prompt"

    # PAM helper binary — talks to rosecd over D-Bus to unlock providers
    install -Dm755 "${srcdir_inner}/rosec-pam-unlock" \
        "${pkgdir}/usr/lib/rosec/rosec-pam-unlock"

    # PAM module (native .so — stashes password in auth, forks helper in session)
    if [[ -f "${srcdir_inner}/pam_rosec.so" ]]; then
        install -Dm755 "${srcdir_inner}/pam_rosec.so" \
            "${pkgdir}/usr/lib/security/pam_rosec.so"
    fi

    install -Dm644 "${srcdir_inner}/contrib/pam/org.rosec.PamIdentity1.conf" \
        "${pkgdir}/usr/share/dbus-1/system.d/org.rosec.PamIdentity1.conf"
    install -Dm644 "${srcdir_inner}/contrib/pam/org.rosec.PamIdentity1.service" \
        "${pkgdir}/usr/share/dbus-1/system-services/org.rosec.PamIdentity1.service"
    install -Dm644 "${srcdir_inner}/contrib/pam/rosec-pam-identity.service" \
        "${pkgdir}/usr/lib/systemd/system/rosec-pam-identity.service"

    make -C "${srcdir_inner}/contrib/pam" DESTDIR="${pkgdir}" install-enrollment

    # PAM config snippet (include from /etc/pam.d/system-local-login or screen locker)
    install -Dm644 "${srcdir_inner}/contrib/pam/rosec" \
        "${pkgdir}/etc/pam.d/rosec"

    # Service activation files are generated at runtime by `rosec enable`
    # with the correct binary paths — no static copies shipped.

    # Shell completions
    install -Dm644 "${srcdir_inner}/contrib/bash/rosec.bash" \
        "${pkgdir}/usr/share/bash-completion/completions/rosec"
    install -Dm644 "${srcdir_inner}/contrib/zsh/_rosec" \
        "${pkgdir}/usr/share/zsh/site-functions/_rosec"

    # Docs
    install -Dm644 "${srcdir_inner}/README.md" \
        "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    # License
    install -Dm644 "${srcdir_inner}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
