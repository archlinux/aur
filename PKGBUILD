# Maintainer: Lamco Development LLC <office@lamco.io>
#
# lamboot-tools-bin: the Linux UEFI boot toolkit, packaged from the published
# release tarball. The shell suite is shipped as-is; the bundled component
# binaries (lamboot-capcheck, lamboot-reader) are the prebuilt static-musl
# binaries carried in the tarball under vendor/bin/<arch>/, which makes this a
# -bin package. Their source is on crates.io and GitHub.

pkgname=lamboot-tools-bin
_pkgname=lamboot-tools
pkgver=0.10.1
pkgrel=1
pkgdesc="Linux UEFI boot toolkit: diagnose, repair, migrate (GRUB/systemd-boot/rEFInd/Limine/LamBoot)"
arch=('x86_64' 'aarch64')
url="https://lamco.ai/products/lamboot-tools/"
license=('MIT OR Apache-2.0')
# bash + the userspace the scripts call; python3 for lamboot-inspect.
depends=('bash' 'python3' 'awk' 'util-linux' 'coreutils' 'findutils' 'sed'
         'efibootmgr' 'dosfstools')
makedepends=('make')
# packaging/dependencies.tsv is the one table every channel's dependencies come
# from. Arch has no Recommends, so every weak dependency is an optdepends.
optdepends=('gptfdisk: GPT partitioning for lamboot-migrate'
            'parted: partition table changes in lamboot-migrate'
            'jq: richer JSON post-processing and the capcheck bridge'
            'rsync: file migration in lamboot-migrate'
            'file: file type checks'
            'openssl: Secure Boot key generation'
            'binutils: Unified Kernel Image sections'
            'virt-firmware: OVMF variable stores for virt-fw-vars'
            'mokutil: Secure Boot MOK enrollment'
            'sbsigntools: Secure Boot signing in lamboot-signing-keys'
            'bubblewrap: the sandbox for offline repair'
            'qemu-img: disk-image handling for lamboot-uki-build'
            'tpm2-tools: TPM checks'
            'cryptsetup: encrypted root checks in lamboot-migrate'
            'dracut: initramfs checks'
            'systemd-ukify: Unified Kernel Image builds')
provides=('lamboot-tools' 'lamboot-capcheck' 'lamboot-reader' 'lamboot-migrate')
conflicts=('lamboot-tools' 'lamboot-capcheck' 'lamboot-reader' 'lamboot-migrate')
# Already-stripped static binaries: do not let makepkg re-strip them.
options=('!strip')

# One published tarball for every arch; it carries vendor/bin for both arches.
# makepkg checks the detached signature against the maintainer's key below.
source=("${_pkgname}-${pkgver}.tar.gz::https://github.com/lamco-admin/${_pkgname}/releases/download/v${pkgver}/${_pkgname}-${pkgver}.tar.gz"
        "${_pkgname}-${pkgver}.tar.gz.asc::https://github.com/lamco-admin/${_pkgname}/releases/download/v${pkgver}/${_pkgname}-${pkgver}.tar.gz.asc")
sha256sums=('643e16b378be8b3918d639830254c3550fc903ad8f92ce98e0157a68d2a2d070'
            'SKIP')
validpgpkeys=('CA11F781516743D5D9A1A12F17B95B68A50CD3A7')  # Greg Lamberson (Debian packaging)

install=lamboot-tools-bin.install

build() {
    cd "${srcdir}/${_pkgname}-${pkgver}"
    make build PREFIX=/usr
}

package() {
    cd "${srcdir}/${_pkgname}-${pkgver}"

    # Vendor arch directory name matches Arch's $CARCH (x86_64 / aarch64).
    local _va="$CARCH"
    if [ ! -d "vendor/bin/${_va}" ]; then
        echo "error: no vendored binaries for arch '${_va}' in the tarball" >&2
        return 1
    fi

    # The tarball's own install, the one every other channel runs: the shell
    # tools, every library file the ship list names, the Python tools, the man
    # pages, the inspect verdict unit and the examples. lamboot-inspect is left
    # to the alternatives helper (LamBoot's own package installs the same tool,
    # and two packages can't own one path); the unit is enabled by the install
    # script below.
    make install DESTDIR="${pkgdir}" PREFIX=/usr INSPECT_MODE=alternatives \
        ENABLE_UNITS=0 INSTALL_FIRMWARE=0

    # Vendored component binaries, arch-matching, byte for byte as shipped.
    install -Dm0755 "vendor/bin/${_va}/lamboot-capcheck" "${pkgdir}/usr/bin/lamboot-capcheck"
    install -Dm0755 "vendor/bin/${_va}/lamboot-reader"   "${pkgdir}/usr/bin/lamboot-reader"

    # Licenses -> Arch convention, with the bundled-binary third-party notices.
    install -Dm0644 LICENSE-MIT    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
    install -Dm0644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
    local _n
    for _n in vendor/notices/*.md; do
        [ -f "${_n}" ] && install -Dm0644 "${_n}" "${pkgdir}/usr/share/licenses/${pkgname}/$(basename "${_n}")"
    done
    install -Dm0644 vendor/BINARY-PROVENANCE.txt "${pkgdir}/usr/share/doc/${_pkgname}/BINARY-PROVENANCE.txt"
}
