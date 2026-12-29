# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation/Mesmerize>
# mesmerize-edid-type7: the one kernel patch behind 144 Hz (and 288 Hz at 1080p) on HDMI 2.1 TVs that list
# their top modes only in a CTA-861 Type VII video timing block. The package carries the patch and its notes.
# Standalone copy of packaging/mesmerize-edid-type7/PKGBUILD for the AUR: the patch and README are fetched
# from the Mesmerize repository at the pinned commit (branch edid-type7).
# The patch is GPL-2.0-only, written with AI assistance (disclosed in the cover letter; see the README).
pkgname=mesmerize-edid-type7
pkgver=1.0
pkgrel=1
pkgdesc='EDID patch for Linux 7.4: reads the CTA-861 Type VII video timings (144 Hz and 288 Hz modes on HDMI 2.1 TVs)'
arch=(any)
url=https://github.com/TheAssFoundation/Mesmerize
license=(GPL-2.0-only)
_commit=59b7b026ef33b2025d86a899ee856e7cce8edbd7
source=("mesmerize::git+https://github.com/TheAssFoundation/Mesmerize.git#commit=${_commit}")
sha256sums=('SKIP')

package() {
  local src="$srcdir/mesmerize/packaging/mesmerize-edid-type7"
  local share="$pkgdir/usr/share/mesmerize/kernel-patches/linux-7.4"
  install -Dm644 "$src/0001-drm-edid-parse-the-CTA-861-Type-VII-video-timing-block.patch" \
    "$share/0001-drm-edid-parse-the-CTA-861-Type-VII-video-timing-block.patch"
  install -Dm644 "$src/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
