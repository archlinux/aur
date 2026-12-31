# Maintainer: Lamco Development LLC <office@lamco.io>
# SPDX-License-Identifier: 0BSD
#
# The from-source `lamboot` package. It builds the bootloader and its
# diagnostic modules from the public source tag and ships them UNSIGNED. They
# work with Secure Boot off, or with your own enrolled key and your own
# signature on the loader. For Secure Boot through shim, install `lamboot-bin`
# instead: it repackages the signed release build.
#
# Why 0BSD above: ArchWiki requires the packaging sources (this PKGBUILD) to be
# 0BSD for a package to be eligible for [extra]. The software itself stays
# MIT OR Apache-2.0.
#
# Why rust-src and RUSTC_BOOTSTRAP: Arch's `rust` ships the standard library
# for the host only, with no precompiled core and alloc for the UEFI targets
# (rustup's toolchain carries them). So cargo builds core and alloc from
# rust-src with -Zbuild-std, and RUSTC_BOOTSTRAP lets the stable compiler take
# the -Z flags. The compiler is stable; nothing needs nightly.
#
# Why SKIP below: the dev tree never carries checksums (packaging/PACKAGING.md
# section 4). The publish pipeline (update-aur.sh) stamps the real ones from the
# source archive and the local files before anything is staged.

pkgname=lamboot
pkgver=0.18.0
pkgrel=1
pkgdesc="Memory-safe Rust UEFI bootloader, built from source and unsigned (for Secure Boot through shim use lamboot-bin)"
arch=('x86_64')
url="https://lamco.ai/products/lamboot/"
# LamBoot's own code is MIT OR Apache-2.0. The EFI binaries also link Rust
# crates under MIT, Apache-2.0, MPL-2.0 and MIT-0 (THIRD_PARTY_NOTICES.md).
license=('MIT OR Apache-2.0' 'MIT' 'Apache-2.0' 'MPL-2.0' 'MIT-0')
# efibootmgr: lamboot-install registers the UEFI boot entry (it runs it by name,
# so namcap can't see the need). python: lamboot-inspect and lamboot-monitor.py are python3.
depends=('efibootmgr' 'python')
makedepends=('rust' 'rust-src')
optdepends=(
    'lvm2: boot from LVM roots'
    'cryptsetup: boot from LUKS roots'
    'sbsigntools: sign the loader with your own Secure Boot key'
    'tpm2-tools: read and extend PCR values for measured boot'
)
provides=("lamboot=$pkgver")
conflicts=('lamboot-bin')
# The loader and modules are PE images, not ELF: strip would corrupt them.
options=('!strip' '!debug')
install=lamboot.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/lamco-admin/lamboot/archive/refs/tags/v$pkgver.tar.gz"
        '95-lamboot.hook')
sha256sums=('bf030d3954b8677841498fb580e840f0b83e17563274eb5835a77752c5243430' '554baf3e8575aee863c16a6acfc319e358dbd91046900d8fa5c956925323598f')

_target=$CARCH-unknown-uefi
_modules=(nvme-diag mem-quick pci-inventory diag-shell)

_cargo_env() {
    export CARGO_HOME="$srcdir/cargo-home"
    export RUSTC_BOOTSTRAP=1
    # Replaces makepkg's RUSTFLAGS on purpose: the host flags (frame pointers,
    # debug info) mean nothing for a PE image. The remaps keep the build
    # directory out of the panic strings, as build.sh does. /Brepro stops the
    # linker stamping the build time into the PE header, so two builds of the
    # same source give the same bytes.
    export RUSTFLAGS="-Clink-arg=/Brepro --remap-path-prefix=$CARGO_HOME/registry/src=/cargo/registry --remap-path-prefix=$srcdir/$pkgname-$pkgver=/lamboot"
    export CARGO_TARGET_DIR=target
}

_std_flags=(-Zbuild-std=core,alloc,compiler_builtins -Zbuild-std-features=compiler-builtins-mem)

prepare() {
    cd "$pkgname-$pkgver"
    _cargo_env
    cargo fetch --locked --target "$_target" "${_std_flags[@]}"
}

build() {
    cd "$pkgname-$pkgver"
    _cargo_env
    # The same crates build.sh builds, minus its signing step: no sign-lamboot.sh
    # and no db.key. --frozen keeps the committed Cargo.lock authoritative and
    # the build offline.
    cargo build --frozen --release --target "$_target" "${_std_flags[@]}" \
        -p lamboot-core $(printf -- '-p %s ' "${_modules[@]}")

    # Man pages come from the tools' own help text, so they can't fall behind.
    install -d man/man1 man/man8
    tools/registry-to-man tools/lamboot-inspect man/man1 >/dev/null
    tools/help-to-man tools/lamboot-install lamboot-install 8 "$pkgver" \
        "install, update or remove the LamBoot UEFI bootloader" man/man8/lamboot-install.8
    # A tag of 0.17.1 or earlier has no lamboot-pcrlock.
    [ ! -f tools/lamboot-pcrlock ] || tools/help-to-man tools/lamboot-pcrlock lamboot-pcrlock 8 "$pkgver" \
        "write the systemd-pcrlock component files for LamBoot" man/man8/lamboot-pcrlock.8
}

package() {
    local src="$srcdir/$pkgname-$pkgver"
    local stage="$pkgdir/usr/share/lamboot"
    local efi="$stage/EFI/LamBoot"
    local out="$src/target/$_target/release"
    local tool mod

    # 1. The loader and modules, unsigned. lamboot-core's binary is named
    #    lambootx64 for every target. lamboot-install deploys these from
    #    /usr/share/lamboot to the ESP when the operator runs it.
    install -d "$efi/modules"
    install -m0644 "$out/lambootx64.efi" "$efi/lambootx64.efi"
    for mod in "${_modules[@]}"; do
        install -m0644 "$out/$mod.efi" "$efi/modules/$mod.efi"
    done
    install -m0644 "$src/examples/policy.toml" "$efi/policy.toml"
    install -m0644 "$src/lamboot-modules/manifest.toml" "$efi/modules/manifest.toml"

    # 2. The installer and the tools it deploys, where it looks for them.
    #    sign-lamboot.sh and its key helpers stay for operators who sign with
    #    their own key.
    for tool in lamboot-install lamboot-inspect lamboot-kernel-hook lamboot-bootorder-guard \
                lamboot-trust-rotate lamboot-inspect-alternative lamboot-host-sampler \
                lamboot-monitor.py build-ovmf-vars.sh sign-lamboot.sh sign-unlock sign-lock; do
        install -Dm0755 "$src/tools/$tool" "$stage/$tool"
    done
    [ ! -f "$src/tools/lamboot-pcrlock" ] || install -Dm0755 "$src/tools/lamboot-pcrlock" "$stage/lamboot-pcrlock"
    cp -a "$src/tools/lamboot_inspect" "$stage/lamboot_inspect"
    find "$stage/lamboot_inspect" -name '__pycache__' -type d -prune -exec rm -rf {} +
    install -Dm0644 "$src/lib/esp-deploy.sh" "$stage/lib/esp-deploy.sh"

    # 3. Kernel-event hooks and the systemd units, staged for lamboot-install to
    #    copy into place (the Debian postinst.d scripts, the kernel-install
    #    plugin, the BootOrder guard and the Proxmox sampler units).
    install -d "$stage/systemd" "$stage/kernel-hooks" "$stage/kernel-install"
    install -m0644 "$src"/systemd/* "$stage/systemd/"
    # For image-based systems; shipped disabled.
    install -Dm0644 "$src/systemd/lamboot-update.service" \
        "$pkgdir/usr/lib/systemd/system/lamboot-update.service"
    install -m0755 "$src"/kernel-hooks/* "$stage/kernel-hooks/"
    install -m0755 "$src/kernel-install/90-lamboot.install" "$stage/kernel-install/"

    chmod -R u=rwX,go=rX "$stage"
    # esp-deploy.sh and the units are sourced or read, not executed, so they
    # stay 0644.

    # 4. Operator commands on PATH as relative symlinks into the staged tree, so
    #    each script's realpath-based sibling lookups resolve. The staged units
    #    hardcode /usr/bin/lamboot-install, so /usr/bin (not /usr/sbin).
    #    /usr/bin/lamboot-inspect and its man page are made by lamboot.install:
    #    lamboot-tools installs the same tool, and two packages can't own a path.
    install -d "$pkgdir/usr/bin"
    ln -s ../share/lamboot/lamboot-install "$pkgdir/usr/bin/lamboot-install"
    ln -s ../share/lamboot/sign-lamboot.sh "$pkgdir/usr/bin/lamboot-sign"

    # 5. esp-deploy.sh at the literal path lamboot-install checks first. It's
    #    /usr/lib/lamboot, not $(get_libdir): that's /usr/lib64 on some hosts
    #    and the installer doesn't look there.
    install -Dm0644 "$src/lib/esp-deploy.sh" "$pkgdir/usr/lib/lamboot/esp-deploy.sh"

    # 6. The pacman hook. pacman never calls kernel-install, so the staged
    #    90-lamboot.install plugin does nothing on Arch, and this hook is the
    #    only thing that refreshes the BLS entries and manifest hashes on a
    #    kernel upgrade. A copy under /usr/share/lamboot/aur lets the archinstall
    #    plugin seed it into a chroot before this package is installed.
    install -Dm0644 "$srcdir/95-lamboot.hook" "$pkgdir/usr/share/libalpm/hooks/95-lamboot.hook"
    install -Dm0644 "$srcdir/95-lamboot.hook" "$stage/aur/95-lamboot.hook"

    # 7. Man pages and shell completions to the standard discovery paths.
    install -d "$stage/man"
    gzip -9n -c "$src/man/man1/lamboot-inspect.1" > "$stage/man/lamboot-inspect.1.gz"
    chmod 0644 "$stage/man/lamboot-inspect.1.gz"
    install -Dm0644 "$src/tools/man/lamboot-sign.1" "$pkgdir/usr/share/man/man1/lamboot-sign.1"
    install -Dm0644 "$src/man/man8/lamboot-install.8" "$pkgdir/usr/share/man/man8/lamboot-install.8"
    [ ! -f "$src/man/man8/lamboot-pcrlock.8" ] || install -Dm0644 "$src/man/man8/lamboot-pcrlock.8" \
        "$pkgdir/usr/share/man/man8/lamboot-pcrlock.8"
    install -Dm0644 "$src/tools/completions/lamboot-inspect.bash" \
        "$pkgdir/usr/share/bash-completion/completions/lamboot-inspect"
    install -Dm0644 "$src/tools/completions/_lamboot-inspect" \
        "$pkgdir/usr/share/zsh/site-functions/_lamboot-inspect"

    # 8. Documentation.
    install -d "$pkgdir/usr/share/doc/lamboot"
    cp -a "$src/docs/." "$pkgdir/usr/share/doc/lamboot/"
    install -Dm0644 "$src/README.md" "$pkgdir/usr/share/doc/lamboot/README.md"
    install -Dm0644 "$src/QUICKSTART.md" "$pkgdir/usr/share/doc/lamboot/QUICKSTART.md"
    install -Dm0644 "$src/CHANGELOG.md" "$pkgdir/usr/share/doc/lamboot/CHANGELOG.md"
    install -Dm0644 "$src/SECURITY.md" "$pkgdir/usr/share/doc/lamboot/SECURITY.md"

    # 9. Licenses to the Arch discovery path: the dual license and the notices
    #    of the crates linked into the binaries.
    local lic
    for lic in LICENSE LICENSE-MIT LICENSE-APACHE THIRD_PARTY_NOTICES.md; do
        install -Dm0644 "$src/$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
}

# vim: set ts=4 sw=4 et:
