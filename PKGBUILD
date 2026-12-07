# Maintainer: Aaron Bockelie <aaronsb@gmail.com>

pkgname=ya-claude
pkgver=18.35363.2
pkgrel=1
pkgdesc="Claude Desktop from Anthropic's official Debian build, verified at build time against their signed apt index"
arch=('x86_64')
url="https://claude.com/download"
license=('LicenseRef-Proprietary')

# Fingerprint of "Anthropic Claude Code Release Signing <security@anthropic.com>",
# cross-checked against four independent sources on 2026-08-12: the published
# install docs, downloads.claude.ai/claude-desktop/key.asc, the apt index
# signature itself, and the key embedded in the .deb's own postinst.
_fpr='31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE'

_apt="https://downloads.claude.ai/claude-desktop/apt/stable"
_deb="claude-desktop_${pkgver}_amd64.deb"
# The index files move under a fixed upstream name and carry SKIP sums, so
# makepkg would reuse a copy left in the build or SRCDEST directory from an
# earlier version. The pkgver in the local name forces a fresh index per bump.
_idx="${pkgname}-${pkgver}"

# virtiofsd is a hard dependency, not a Cowork option: the app resolves it from
# /usr/libexec then /usr/bin and only falls back to its own bundled copy on
# Ubuntu 22.x, so on Arch the system binary is the only one ever reached.
# Verified by reading the resolver in resources/app.asar (1.28929.0).
#
# libgcc + libstdc++ rather than gcc-libs: that is now a metapackage pulling
# libasan/libtsan/libubsan/libgfortran/libquadmath, none of which are linked.
# libsecret and libnotify carry no NEEDED entry but appear as dlopen strings.
# libdrm, libxtst and util-linux-libs are upstream Depends we could not confirm
# independently; kept on upstream's authority rather than dropped.
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc'
         'gtk3' 'hicolor-icon-theme' 'libcap-ng' 'libcups' 'libdrm' 'libgcc'
         'libnotify' 'libseccomp' 'libsecret' 'libstdc++' 'libx11' 'libxcb'
         'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon'
         'libxrandr' 'libxtst' 'mesa' 'nspr' 'nss' 'pango' 'systemd-libs'
         'util-linux-libs' 'virtiofsd' 'xdg-desktop-portal' 'xdg-utils')

# Cowork boots a VM; without these the app reports it unsupported and the rest
# of the package still works. Optional rather than required so that installing a
# chat client never drags in a virtualisation stack a machine hasn't opted into.
# Hosts that already run QEMU satisfy these with what they have.
optdepends=('qemu-system-x86: Cowork agent VM'
            'edk2-ovmf: UEFI firmware for the Cowork agent VM'
            'gnome-keyring: credential storage via Secret Service'
            'kwallet: credential storage on KDE Plasma'
            'xdg-desktop-portal-gtk: portal backend for GTK desktops'
            'xdg-desktop-portal-kde: portal backend for KDE Plasma')

provides=('claude-desktop')
conflicts=('claude-desktop' 'claude-desktop-appimage' 'claude-desktop-extra' 'claude')

# Prebuilt Electron/Chromium: stripping corrupts the V8 snapshot and embedded
# resources, and there is no source to build a -debug package from.
options=('!strip' '!debug')

source=("${_deb}::${_apt}/pool/main/c/claude-desktop/${_deb}"
        "${_idx}-Release::${_apt}/dists/stable/Release"
        "${_idx}-Release.gpg::${_apt}/dists/stable/Release.gpg"
        "${_idx}-Packages::${_apt}/dists/stable/main/binary-amd64/Packages"
        'anthropic-release-signing.key')

# Release, Release.gpg and Packages are re-signed and appended to on every
# upstream release, so no fixed hash exists; prepare() authenticates them by
# signature instead. The .deb hash is pinned and additionally re-derived from
# the signed index, so a wrong value fails twice.
sha256sums=('524f1235f3d5b49bcd7351569def75c5744155d81db4f1c2d05c42e94f40ea40'
            'SKIP'
            'SKIP'
            'SKIP'
            'bd70a5e4a268002704024ceba7f8446024114e94f3f0bdd11c23a9e592be81c6')

noextract=("${_deb}")

prepare() {
  cd "$srcdir"

  local keyring="$srcdir/.gnupg"
  rm -rf "$keyring"
  install -dm700 "$keyring"
  gpg --homedir "$keyring" --batch --quiet --import anthropic-release-signing.key

  local got
  got=$(gpg --homedir "$keyring" --batch --with-colons --fingerprint \
        | awk -F: '/^fpr:/{print $10; exit}')
  if [[ $got != "$_fpr" ]]; then
    echo "==> signing key is not Anthropic's: $got" >&2
    return 1
  fi

  # Anthropic replaced the clearsigned InRelease with Release + Release.gpg
  # in December 2026; same key, detached signature.
  #
  # The exit status alone also passes a signature from an expired or revoked
  # key, so read gpg's status lines: GOODSIG is emitted only for a key that is
  # neither, and VALIDSIG names the primary key that made the signature.
  local status
  status=$(gpg --homedir "$keyring" --batch --status-fd 1 \
             --verify "${_idx}-Release.gpg" "${_idx}-Release" 2>/dev/null) &&
    grep -q '^\[GNUPG:\] GOODSIG ' <<<"$status" &&
    grep -qE "^\[GNUPG:\] VALIDSIG .* ${_fpr}\$" <<<"$status" || {
    echo "==> Release signature did not verify against ${_fpr}" >&2
    return 1
  }

  # Release authenticates Packages; Packages authenticates the .deb. Scope the
  # lookup to the SHA256 block — the same filenames recur under SHA512.
  local want
  want=$(awk '/^SHA256:/{s=1;next} /^[A-Za-z][A-Za-z0-9-]*:/{s=0}
              s && $3=="main/binary-amd64/Packages" && length($1)==64 {print $1; exit}' "${_idx}-Release")
  if [[ -z $want ]] || ! echo "${want}  ${_idx}-Packages" | sha256sum -c --status -; then
    echo "==> Packages does not match the hash Release signs for it" >&2
    return 1
  fi

  # Stanza state resets at each Package: head, so a stanza that carries no
  # SHA256 cannot donate its version to the next one. Matching on its own rule
  # rather than inside END keeps the match to a single line: awk's exit runs
  # END on the way out, so printing in both places emits the hash twice.
  local signed
  signed=$(awk -v v="$pkgver" '
      $1=="Package:"    { ver=""; sum="" }
      $1=="Version:"    { ver=$2 }
      $1=="SHA256:"     { sum=$2 }
      ver==v && sum!="" { print sum; exit }' "${_idx}-Packages")
  if [[ $signed != "${sha256sums[0]}" ]]; then
    echo "==> ${pkgver} hash in the signed index (${signed:-none}) != pinned ${sha256sums[0]}" >&2
    return 1
  fi

  echo "==> verified ${_deb} against Anthropic's signed index"
}

package() {
  cd "$srcdir"

  # Only the payload. The maintainer scripts register an apt repository and
  # install an AppArmor profile gated on Ubuntu's userns restriction; neither
  # applies here.
  bsdtar -xOf "${_deb}" data.tar.xz | bsdtar -xJf - -C "$pkgdir"

  # Chromium's setuid sandbox helper, for kernels without unprivileged userns.
  chmod 4755 "$pkgdir/usr/lib/claude-desktop/chrome-sandbox"

  rm -r "$pkgdir/usr/share/lintian"

  # Arch installs virtiofsd outside the two paths the app searches.
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/virtiofsd "$pkgdir/usr/bin/virtiofsd"

  # The app opens Debian's firmware names under /usr/share/OVMF, which on Arch
  # is a compat symlink to /usr/share/edk2; the files themselves live in x64/
  # under different names. It derives the VARS path from the CODE path by
  # substring replacement, so both links are required.
  # Verified against edk2-ovmf 202605 on 2026-08-12.
  #
  # namcap reports these two as dangling, because edk2-ovmf is an optdepend
  # rather than a depend — making it required would pull a virtualisation stack
  # onto machines that never asked for one. Unresolved, the app reads no
  # firmware and reports Cowork unsupported, which is accurate; where QEMU is
  # already installed the links resolve. CI allows exactly these two errors.
  install -d "$pkgdir/usr/share/edk2"
  ln -s x64/OVMF_CODE.4m.fd "$pkgdir/usr/share/edk2/OVMF_CODE_4M.fd"
  ln -s x64/OVMF_VARS.4m.fd "$pkgdir/usr/share/edk2/OVMF_VARS_4M.fd"

  install -Dm644 "$pkgdir/usr/share/doc/claude-desktop/copyright" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
