# Maintainer: Claudia Pellegrino <clau@tiqua.de>

pkgname=dkms-boot-health
pkgver=0.1.0
pkgrel=1
pkgdesc='Runs after the DKMS pacman hook to check for build failures that might render the system unbootable'
arch=('any')
url='https://github.com/claui/dkms-boot-health'
license=('Apache-2.0')
depends=('bash' 'mkinitcpio')
makedepends=('python-myst-parser' 'python-sphinx')
options=('!strip')

source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/claui/dkms-boot-health/archive/v${pkgver}.tar.gz"
)

sha512sums=(
  '8ba585dc340d9653e73bda9c91dace1014cd7e4e4b63e34628c52310597f9a10f9123979f5e9738100f8da0d6593ed0dcf3f58aa5252aeeede07efc8de9f300d'
)

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  echo >&2 'Removing unneeded files'
  for dir in 'bin' 'libexec'; do
    find "${dir?}" -name '.*' -exec rm -fv '{}' +
  done

  echo >&2 'Preparing the binstub'
  # shellcheck disable=SC2016  # This isn’t supposed to expand at build time
  printf > 'binstub' \
    '#!/bin/bash\nexec "/usr/lib/%s/bin/$(basename "${0}")" "$@"\n' \
    "${pkgname}"
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  echo >&2 'Generating man page'
  sphinx-build -aqEW -b man doc/sphinx build/man
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  echo >&2 'Packaging the license'
  install -D -m 644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
    'LICENSE'

  echo >&2 'Packaging library files and internal binstubs'
  mkdir -p "${pkgdir}/usr/lib/${pkgname}"
  cp -r --preserve=mode -t "${pkgdir}/usr/lib/${pkgname}" \
    'bin' 'libexec'

  echo >&2 'Packaging external binstubs'
  find 'bin' -mindepth 1 -exec bash -c \
      'install -D -m 755 -T "${1}" "${2}/$(basename "${3}")"' \
      _ 'binstub' "${pkgdir}/usr/bin" '{}' ';'

  echo >&2 'Packaging README.md'
  install -D -m 644 -t "${pkgdir}/usr/share/doc/${pkgname}" \
    'README.md'

  echo >&2 'Packaging the man page'
  install -D -m 644 -t "${pkgdir}/usr/share/man/man1" \
    build/man/*.1

  echo >&2 'Packaging systemd units'
  install -D -m 644 -t "${pkgdir}/usr/lib/systemd/system" \
    contrib/systemd/system/*.service \
    contrib/systemd/system/*.path

  echo >&2 'Packaging pacman hook'
  install -D -m 644 -t "${pkgdir}/usr/share/libalpm/hooks" \
    contrib/pacman/hooks/*.hook
}
