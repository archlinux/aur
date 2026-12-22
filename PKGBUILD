# Maintainer: nadir <nad4reg at gmail.com>
#
# PHP language support for Mayoi: a meta-package, with nothing to build.
# Mayoi's bundled PHP plugin, plugins/php, runs phpactor's language server
# over stdio, and the plugin is embedded in the mayoi package at build time,
# so this only gathers the dependencies: phpactor, from the AUR, and the php
# it runs on. The plugin starts off until turned on in Mayoi's Plugins page.
# The lower bound on mayoi is the release that carries plugins/php; adjust
# it if the plugin lands in another one.
pkgname=mayoi-php
pkgver=1
pkgrel=1
pkgdesc="PHP language support for Mayoi: phpactor, the language server its bundled PHP plugin runs"
arch=('any')
url="https://github.com/sorrycc/Mayoi"
license=('MIT')
depends=('mayoi>=0.23.13' 'php' 'phpactor')

package() {
  # What the package is and how to turn the plugin on, where docs go.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/doc/mayoi-php/README.md" <<'EOF'
mayoi-php gathers the dependencies of PHP language support in Mayoi:
phpactor, the language server Mayoi's bundled PHP plugin runs over stdio,
and the php it runs on. The plugin itself is embedded in the mayoi package.

The plugin starts off. Turn it on in Mayoi's Plugins page of the settings
window, or with the Turn On a PHP file offers. Its path setting names
phpactor when it is not on the path. phpactor comes from the AUR:
https://aur.archlinux.org/packages/phpactor
EOF
}
