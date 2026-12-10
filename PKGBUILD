# Maintainer: Phosphor Works Team <fuddlesworth at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2026 Phosphor Works Team
# SPDX-License-Identifier: GPL-3.0-or-later

pkgname=plasmazones-bin
# pkgver/pkgrel are placeholders; CI overwrites them with the release tag
# before publishing. See update-aur.sh in this directory.
pkgver=3.6.1
pkgrel=2
# The GitHub release the tarball is downloaded from. v$pkgver for a normal
# release; a rebuild-only republish lives on its own v$pkgver-r$pkgrel
# release, because a published release is immutable and cannot take new
# assets. CI rewrites this alongside pkgver/pkgrel.
_release=v3.6.1-r2
pkgdesc='Window snapping, tiling and scrolling for KDE Plasma (binary)'
arch=('x86_64')
url='https://github.com/phosphorworks/PlasmaZones'
# Dual-licensed: the main daemon + KCM + editor are GPL-3.0-or-later; the
# bundled Phosphor component shared libraries are LGPL-2.1-or-later. The
# binary tarball contains all of them so both licenses apply to this
# package.
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later' 'MIT' 'BSL-1.0' 'BSD-3-Clause' 'CC0-1.0' 'HPND-sell-variant')

# KWin: minimum version, NOT an exact pin. The kwin-effect plugin's IID embeds
# KWin's exact upstream version string and KWin refuses to load an effect whose
# IID doesn't match its own version (even across patch bumps, e.g. 6.7.0 ->
# 6.7.1). An exact `kwin=<ver>` pin, however, makes pacman hold KWin back on
# -Syu whenever a newer KWin lands before this package is rebuilt, stranding the
# desktop in a half-upgraded Plasma ("No KScreen backend found", black screen).
# This prebuilt's effect therefore only *loads* on systems running the exact
# KWin it was built against; on any other 6.7+ KWin the package still installs
# and core tiling (daemon + layer-shell QPA plugin) works — KWin just skips the
# mismatched effect (the .so is inert, never loaded), so only the drag overlay
# is missing until a matching rebuild.
depends=(
    'qt6-base'
    'qt6-declarative'
    'qt6-shadertools'
    'qt6-svg'
    'kconfig'
    'kconfigwidgets'
    'kirigami'
    'kcmutils'
    'kglobalaccel'
    'kcolorscheme'
    'qt6-wayland'
    'kwin>=6.7.0'
    # plasmazonesd draws its overlays through Vulkan only.
    'vulkan-icd-loader'
)
optdepends=(
    'vulkan-driver: the Vulkan driver for the GPU, which plasmazonesd needs to draw'
    'plasma-activities: activity-based layouts'
    'hwdata: readable GPU names in the rendering device picker'
)
provides=('plasmazones')
conflicts=('plasmazones' 'plasmazones-git')
source=("$pkgname-$pkgver-$pkgrel.tar.gz::$url/releases/download/$_release/plasmazones-$pkgver-linux-x86_64.tar.gz")
sha256sums=('14985f754ebacb746e4709da8a23cf3d6dc5ad16a94c018025885c18f18ca6b3')
install=plasmazones.install

package() {
    # The release tarball holds the whole install prefix, including the
    # private copy of the Phosphor libraries in
    # usr/lib/phosphor-works/plasmazones. A straight copy keeps it.
    cp -a "$srcdir/plasmazones-linux-x86_64/usr" "$pkgdir/usr"

    # License files — GPL-3.0-or-later (main) + LGPL-2.1-or-later (the
    # bundled Phosphor component libraries). The release tarball carries
    # both at its root, so install from there rather than assuming they
    # exist in $srcdir.
    install -Dm644 "$srcdir/plasmazones-linux-x86_64/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/plasmazones-linux-x86_64/COPYING.LESSER" \
        "$pkgdir/usr/share/licenses/$pkgname/COPYING.LESSER"
}
