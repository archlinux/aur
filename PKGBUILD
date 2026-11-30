# Maintainer: Hector <hsearaDOTatDOTgmailDOTcom>

pkgname=gromacs-charmm36
pkgver=202602
pkgrel=1
pkgdesc='CHARMM36 and CHARMM36m force fields in GROMACS format, including LJ-PME and CGenFF variants.'
url='https://mackerell.umaryland.edu/charmm_ff.shtml#gromacs'
license=('GPL')
arch=('any')
depends=('gromacs')

_ffnames=(
  charmm36-feb2026_cgenff-5.0
  charmm36-feb2026_ljpme_cgenff-5.0
  charmm36-feb2026_cgenff-4.6
  charmm36-feb2026_ljpme_cgenff-4.6
)

source=()
for _ff in "${_ffnames[@]}"; do
  source+=("${_ff}.ff.tgz::https://mackerell.umaryland.edu/download.php?filename=CHARMM_ff_params_files/${_ff}.ff.tgz")
done

sha256sums=('c2b0c70e21cced150528ee25d205e5bd3367a5e55e85c2ff0403911980528151'
            'b2221dcba73066b6b5c30a52b9894216d03ea6c3e68206d9ce43857dd8116c21'
            '7041529806f849b7f2f0b68b0be211a7d93103e38f0b4f2d2b6168e84c9cc6a9'
            '2339e799cf26bef037d240574b97283e1e22794178dace12f86f1a349f3fab1b')

package() {
  local _top="$pkgdir/usr/share/gromacs/top"
  local _top_plumed="$pkgdir/opt/gromacs-plumed/share/gromacs/top"

  install -d "$_top" "$_top_plumed"

  local _ff
  for _ff in "${_ffnames[@]}"; do
    msg2 "Installing ${_ff}"
    cp -r "$srcdir/${_ff}.ff" "$_top/"
    ln -s "/usr/share/gromacs/top/${_ff}.ff" \
      "$_top_plumed/${_ff}.ff"
  done

  find "$_top" -type d -exec chmod 755 {} +
  find "$_top" -type f -exec chmod 644 {} +
}
