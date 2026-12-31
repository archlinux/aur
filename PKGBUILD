# Maintainer: Lamberson Co <greg@lamco.io>

# Prebuilt-signed channel. This repackages the published -bin release artifact
# (the Secure Boot-signed .efi + host tooling) rather than building from source,
# so it needs neither the nightly *-unknown-uefi toolchain nor the signing keys
# at package-build time. The build-from-source recipe is the sibling `lamboot`
# package; per AUR convention the prebuilt one carries the -bin suffix.
pkgname=lamboot-bin
pkgver=0.18.0
pkgrel=1
pkgdesc="Memory-safe Rust UEFI bootloader with native BLS, multiboot-aware menu, TPM measurements, and JSON-typed installer protocol (prebuilt signed)"
# Each architecture has its own release tarball, from 0.17.1 on.
arch=('x86_64' 'aarch64')
url="https://lamco.ai/products/lamboot/"
# LamBoot's own code is MIT OR Apache-2.0. The EFI binaries also link Rust
# crates under MIT, Apache-2.0, MPL-2.0 and MIT-0 (THIRD_PARTY_NOTICES.md). No
# third-party filesystem drivers ship from 0.17.0 on.
license=('MIT OR Apache-2.0' 'MIT' 'Apache-2.0' 'MPL-2.0' 'MIT-0')
# efibootmgr: lamboot-install registers the UEFI boot entry. python: lamboot-inspect
# and lamboot-monitor.py are python3. Both are runtime needs of the staged tools.
depends=('efibootmgr' 'python')
optdepends=(
    'mokutil: enroll the LamBoot signing certificate as a MOK under shim'
    'sbsigntools: re-sign LamBoot binaries with your own Secure Boot DB key'
    'tpm2-tools: read/extend PCR values for measured-boot integration'
    'shim-signed: Microsoft-signed shim for the Secure Boot chain'
)
provides=("lamboot=$pkgver")
conflicts=('lamboot')
# The .efi is a Secure Boot-signed PE: stripping rewrites section headers and
# breaks the signature, so disable strip and debug-package generation.
options=('!strip' '!debug')

# The pacman hook shipped alongside this PKGBUILD, and per architecture the
# published artifact with its checksum and detached signature.
_url="https://github.com/lamco-admin/lamboot/releases/download/v${pkgver}"
source=('95-lamboot.hook')
source_x86_64=(
    "${_url}/lamboot-${pkgver}-x86_64.tar.gz"
    "${_url}/lamboot-${pkgver}-x86_64.tar.gz.sha256"
    "${_url}/lamboot-${pkgver}-x86_64.tar.gz.asc"
)
source_aarch64=(
    "${_url}/lamboot-${pkgver}-aarch64.tar.gz"
    "${_url}/lamboot-${pkgver}-aarch64.tar.gz.sha256"
    "${_url}/lamboot-${pkgver}-aarch64.tar.gz.asc"
)
# The publish pipeline stamps each tarball's digest at publish time
# (render-at-publish); they are SKIP placeholders in the dev tree so a
# packaging-only revision never has to carry a committed hash.
sha256sums=('SKIP')
sha256sums_x86_64=('32031290f05fd989cbd21ccc7266a62c6d097b2f6134743009077ed082d882e7' 'SKIP' 'SKIP')
sha256sums_aarch64=('3f63752773a2bb82b9213c7587acccba82f6810e094ddfa379fc35f2a876f617' 'SKIP' 'SKIP')
b2sums=('SKIP')
b2sums_x86_64=('dd3d7de115a3534f90f7ecc19852e9170fc5cc9525a28b4465dac4b0f257fc12c54a0b16bf92893525f0c8c89265d14140ebdd26f2f0c6e2df6e2a6d7b9cb4c6' 'SKIP' 'SKIP')
b2sums_aarch64=('865f195fd28335cbd64d01fe39724572f52c7affacabfbab0c4349b0eac75b899073829da411d85bf7611a8e196f7f0fc9bfa12dd56bcb821a77f8d055a64d25' 'SKIP' 'SKIP')

# OpenPGP key of the detached .asc: the Lamco release key, on
# keyserver.ubuntu.com. makepkg checks the signature once the key is imported
# (gpg --recv-keys); without this line it refused the build as untrusted.
validpgpkeys=('CA11F781516743D5D9A1A12F17B95B68A50CD3A7')

install=lamboot-bin.install

package() {
    local src="$srcdir/lamboot-${pkgver}"
    local stage="$pkgdir/usr/share/lamboot"

    # 1. Stage the whole distribution under /usr/share/lamboot. lamboot-install
    #    treats this as SRC_DIR (it searches /usr/share/lamboot first) and copies
    #    from it into the operator's ESP at runtime. Exclude packaging/build
    #    metadata, the docs/man/completions/licenses that go to their own paths
    #    below, and python bytecode. cp the explicit payload entries (not cp -a .)
    #    so the excludes are exact and nothing extraneous lands in the tree.
    install -d "$stage"
    cp -a "$src/EFI"                  "$stage/"
    cp -a "$src/lib"                  "$stage/"
    cp -a "$src/systemd"             "$stage/"
    cp -a "$src/kernel-install"      "$stage/"
    cp -a "$src/kernel-hooks"        "$stage/"
    cp -a "$src/lamboot_inspect"     "$stage/"
    cp -a "$src/lamboot-install"     "$stage/"
    cp -a "$src/lamboot-inspect"     "$stage/"
    cp -a "$src/sign-lamboot.sh"     "$stage/"
    cp -a "$src/sign-unlock"         "$stage/"
    cp -a "$src/sign-lock"           "$stage/"
    cp -a "$src/lamboot-kernel-hook" "$stage/"
    # Present from 0.17.0; an older tarball doesn't have them.
    [ -f "$src/lamboot-trust-rotate" ] && cp -a "$src/lamboot-trust-rotate" "$stage/"
    [ -f "$src/lamboot-inspect-alternative" ] && cp -a "$src/lamboot-inspect-alternative" "$stage/"
    [ -f "$src/lamboot-pcrlock" ] && cp -a "$src/lamboot-pcrlock" "$stage/"
    # lamboot-install looks for the BootOrder guard here; without it every
    # kernel-upgrade --update reports a packaging defect and exits partial.
    # pacman-hooks/ isn't staged: The package installs 95-lamboot.hook itself
    # (below), and lamboot-install leaves a package-owned hook alone.
    cp -a "$src/lamboot-bootorder-guard" "$stage/"
    cp -a "$src/lamboot-monitor.py"  "$stage/"
    cp -a "$src/lamboot-host-sampler" "$stage/"
    cp -a "$src/lamboot-signing.der" "$stage/"
    cp -a "$src/build-ovmf-vars.sh"  "$stage/"
    # LamBoot's prepared OVMF vars are x86_64 firmware; the aarch64 tarball
    # has none.
    [ -f "$src/OVMF_VARS_lamboot.fd" ] && cp -a "$src/OVMF_VARS_lamboot.fd" "$stage/"

    # Drop any python bytecode that slipped into the staged package.
    find "$stage" -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true
    find "$stage" -name '*.pyc' -delete 2>/dev/null || true

    # 2. Normalise staged perms: dirs 0755, files 0644, but keep +x on the
    #    operator scripts the dev tree shipped executable. u=rwX,go=rX clears the
    #    group/other-write bit a dev umask may leave and sets the directory/data
    #    split; the chmod afterward restores +x on the executables.
    chmod -R u=rwX,go=rX "$stage"
    chmod 0755 \
        "$stage/lamboot-install" \
        "$stage/lamboot-inspect" \
        "$stage/sign-lamboot.sh" \
        "$stage/sign-unlock" \
        "$stage/sign-lock" \
        "$stage/lamboot-kernel-hook" \
        "$stage/lamboot-bootorder-guard" \
        "$stage/lamboot-monitor.py" \
        "$stage/lamboot-host-sampler" \
        "$stage/build-ovmf-vars.sh"
    [ -f "$stage/lamboot-pcrlock" ] && chmod 0755 "$stage/lamboot-pcrlock"
    # esp-deploy.sh is sourced, not executed, so it stays 0644 (matches the deb).

    # 3. Operator CLIs on PATH as relative symlinks into the staged tree. They
    #    must be symlinks (not copies) so each script's realpath-based sibling
    #    lookups resolve: lamboot-inspect imports the adjacent lamboot_inspect
    #    package, and sign-lamboot.sh finds sign-unlock/sign-lock next to it. The
    #    staged systemd units hardcode /usr/bin/lamboot-install, so /usr/bin (not
    #    /usr/sbin) is required.
    install -d "$pkgdir/usr/bin"
    ln -s ../share/lamboot/lamboot-install "$pkgdir/usr/bin/lamboot-install"
    # /usr/bin/lamboot-inspect and its man page are made by lamboot-bin.install:
    # lamboot-tools installs the same tool, and two packages can't own one path.
    ln -s ../share/lamboot/sign-lamboot.sh "$pkgdir/usr/bin/lamboot-sign"

    # 4. esp-deploy.sh at the literal canonical path lamboot-install checks first.
    #    Must be /usr/lib/lamboot, NOT $(get_libdir): on x86_64 that is /usr/lib64
    #    and lamboot-install does not look there.
    install -Dm0644 "$src/lib/esp-deploy.sh" "$pkgdir/usr/lib/lamboot/esp-deploy.sh"

    # For image-based systems; shipped disabled. 0.17.1 and earlier have none.
    [ -f "$src/systemd/lamboot-update.service" ] && install -Dm0644 \
        "$src/systemd/lamboot-update.service" "$pkgdir/usr/lib/systemd/system/lamboot-update.service"

    # 5. Pacman-native kernel hook. This is the one idiomatic exception to "the
    #    package wires no system integration": Arch hooks kernel events through
    #    /usr/share/libalpm/hooks, and the hook merely calls lamboot-install
    #    --update after a kernel-image change (GRUB ships 90-grub.hook the same
    #    way). A copy under /usr/share/lamboot/aur lets the archinstall plugin
    #    seed it into a chroot before this package is installed.
    install -Dm0644 "$srcdir/95-lamboot.hook" \
        "$pkgdir/usr/share/libalpm/hooks/95-lamboot.hook"
    install -Dm0644 "$srcdir/95-lamboot.hook" \
        "$stage/aur/95-lamboot.hook"

    # 6. Man page + shell completions to the standard discovery paths.
    install -d "$stage/man"
    gzip -9n -c "$src/man/man1/lamboot-inspect.1" > "$stage/man/lamboot-inspect.1.gz"
    chmod 0644 "$stage/man/lamboot-inspect.1.gz"
    # Present from 0.17.0; an older tarball doesn't have them.
    [ -f "$src/man/man1/lamboot-sign.1" ] && install -Dm0644 "$src/man/man1/lamboot-sign.1" \
        "$pkgdir/usr/share/man/man1/lamboot-sign.1"
    [ -f "$src/man/man8/lamboot-install.8" ] && install -Dm0644 "$src/man/man8/lamboot-install.8" \
        "$pkgdir/usr/share/man/man8/lamboot-install.8"
    [ -f "$src/man/man8/lamboot-pcrlock.8" ] && install -Dm0644 "$src/man/man8/lamboot-pcrlock.8" \
        "$pkgdir/usr/share/man/man8/lamboot-pcrlock.8"
    install -Dm0644 "$src/completions/lamboot-inspect.bash" \
        "$pkgdir/usr/share/bash-completion/completions/lamboot-inspect"
    install -Dm0644 "$src/completions/_lamboot-inspect" \
        "$pkgdir/usr/share/zsh/site-functions/_lamboot-inspect"

    # 7. Documentation (the docs/ tree only; the top-level README/CHANGELOG/
    #    SECURITY are not staged into /usr/share/lamboot per the contract).
    install -d "$pkgdir/usr/share/doc/lamboot"
    # The -bin tarball is THINNED as of v0.16.5's three-track publish model
    # (stub README, no bundled docs/ tree), so copy docs/ only if it is present.
    # Without this guard, `cp -a "$src/docs/."` aborts package() on the thinned
    # tarball — which broke the v0.16.5 AUR build (caught 2026-07-06).
    [ -d "$src/docs" ] && cp -a "$src/docs/." "$pkgdir/usr/share/doc/lamboot/" || true
    install -Dm0644 "$src/README.md"    "$pkgdir/usr/share/doc/lamboot/README.md"
    install -Dm0644 "$src/CHANGELOG.md" "$pkgdir/usr/share/doc/lamboot/CHANGELOG.md"
    install -Dm0644 "$src/SECURITY.md"  "$pkgdir/usr/share/doc/lamboot/SECURITY.md"

    # 8. Licenses to the Arch discovery path: the dual license and the notices
    #    of the crates linked into the binaries.
    local lic
    for lic in LICENSE LICENSE-MIT LICENSE-APACHE THIRD_PARTY_NOTICES.md; do
        install -Dm0644 "$src/$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
}

# vim: set ts=4 sw=4 et:
