# Maintainer: wubbl0rz <30373916+wubbl0rz@users.noreply.github.com>
#
# Written by tools/aur.sh in https://github.com/wubbl0rz/VmChamp from
# tools/aur/vmchamp-bin.PKGBUILD: the sums are those of the release's
# SHA256SUMS (what its minisign 2 signature with the release key covers;
# written in the same build); the licence files are the release tag's.

pkgname=vmchamp-bin
_tag=v0.1.0-beta.4
pkgver=0.1.0beta.4
pkgrel=1
pkgdesc='Simple and fast sandboxed VMs and containers for your projects, quick tests or AI agents. Single static binary, no dependencies.'
arch=('x86_64')
url='https://github.com/wubbl0rz/VmChamp'
license=('GPL-3.0-only')
optdepends=('docker: container machines'
            'podman: container machines (rootless)')
provides=("vmchamp=${pkgver}")
conflicts=('vmchamp')
# A static Go binary: nothing to strip, no debug package.
options=('!strip' '!debug')
_licences=('LICENSE' 'THIRD-PARTY.md' 'THIRD-PARTY-GO.txt')
source=("vmchamp-${pkgver}::${url}/releases/download/${_tag}/vmchamp-linux-amd64"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/wubbl0rz/VmChamp/${_tag}/LICENSE"
        "THIRD-PARTY.md-${pkgver}::https://raw.githubusercontent.com/wubbl0rz/VmChamp/${_tag}/THIRD-PARTY.md"
        "THIRD-PARTY-GO.txt-${pkgver}::${url}/releases/download/${_tag}/THIRD-PARTY-GO.txt")
sha256sums=('9e5b5faad9b09f3d55f501d53cea4f25ecf6b16234640279e466d71fd157075b'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '40ec25e71c5679b0cafc583599913c289107f1522df9c377a9596cbdcca60802'
            '00e12e0ab342d3adcb85ddaa01c1411059e9293348a76e03e8021c3f875d5b35')

package() {
  install -Dm755 "vmchamp-${pkgver}" "${pkgdir}/usr/bin/vmchamp"

  # The scripts must run the installed vmchamp, not the one in ${pkgdir}
  # that prints them: --path says so; releases up to v0.1.0-beta.2 lack
  # it (unknown option) and name the vmchamp that printed them, which
  # sed rewrites.
  local vmchamp="${pkgdir}/usr/bin/vmchamp" shell file
  for shell in bash zsh fish; do
    case ${shell} in
      bash) file=/usr/share/bash-completion/completions/vmchamp ;;
      zsh) file=/usr/share/zsh/site-functions/_vmchamp ;;
      fish) file=/usr/share/fish/vendor_completions.d/vmchamp.fish ;;
    esac
    install -dm755 "${pkgdir}${file%/*}"
    if ! "${vmchamp}" completion --path /usr/bin/vmchamp "${shell}" >"${pkgdir}${file}" 2>/dev/null; then
      "${vmchamp}" completion "${shell}" >"${pkgdir}${file}"
      sed -i "s|${vmchamp}|/usr/bin/vmchamp|g" "${pkgdir}${file}"
    fi
    if grep -qF "${pkgdir}" "${pkgdir}${file}" || ! grep -qF /usr/bin/vmchamp "${pkgdir}${file}"; then
      echo "${file} does not run /usr/bin/vmchamp" >&2
      return 1
    fi
  done

  # The man pages are the guide's, written by the binary into man1 and
  # man7 (dated by makepkg's SOURCE_DATE_EPOCH); makepkg gzips them.
  "${vmchamp}" internal manpages "${pkgdir}/usr/share/man"
  if [ ! -f "${pkgdir}/usr/share/man/man1/vmchamp.1" ]; then
    echo "no man page vmchamp.1" >&2
    return 1
  fi

  local f
  for f in "${_licences[@]}"; do
    install -Dm644 "${f}-${pkgver}" "${pkgdir}/usr/share/licenses/vmchamp/${f}"
  done
}
