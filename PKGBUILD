# Maintainer: Lamco Development LLC <office@lamco.io>
#
# lamboot-archinstall — registers the LamBoot archinstall plugin so that
# `archinstall` (the Arch Linux guided installer) offers "lamboot" in its
# Bootloader menu and installs it via `lamboot-install` at OS-install time.
#
# Kept SEPARATE from lamboot-bin on purpose: this package pulls python +
# archinstall as deps, which the plain bootloader package should not. Install
# it only when you want install-time archinstall integration:
#     pacman -S lamboot-archinstall   (or an AUR helper)
# then run `archinstall`.
#
# The plugin is Python and isn't compiled, so it comes with this recipe and not
# from the release tarball: update-aur.sh copies the three source files from
# packaging/installers/archinstall/ of the release's correction line, and a fix
# to them is a new pkgrel, not a new release. The SKIP checksums are stamped at
# that point (packaging/PACKAGING.md section 4).

pkgname=lamboot-archinstall
pkgver=0.18.0
pkgrel=1
pkgdesc="archinstall plugin: offer LamBoot as a bootloader in the Arch Linux guided installer"
arch=('x86_64')
url="https://lamco.ai/products/lamboot/"
license=('MIT OR Apache-2.0')
# python + archinstall: the plugin runs inside archinstall's Python.
# lamboot-bin: provides lamboot-install (invoked by the plugin) on the target.
depends=('python' 'archinstall' 'lamboot-bin')
source=('lamboot_plugin.py' 'install-archinstall-plugin.sh' 'README.md')
sha256sums=('85fca674bc76430b81e14a10c3dcdad372b57cbc32da1a227e73b6ca01eda7dd' 'b70d2502495ab47682cffa3870db00ecb085ba331b2a1ba23dd2dc9cfecc751b' 'e866f142012dea38c82dc9f61b511cca371922f6d06750223d530373648f034d')

package() {
    # Register the archinstall entry point into the packaged Python
    # site-packages. install-archinstall-plugin.sh writes lamboot_plugin.py +
    # a .dist-info/ carrying [archinstall.plugin] lamboot = lamboot_plugin:Plugin,
    # which archinstall auto-discovers via importlib.metadata.entry_points().
    # PREFIX="$pkgdir" stages under the package root; PYTHON pins the interpreter
    # whose purelib path the plugin lands in (must match the user's archinstall
    # Python — Arch keeps both current).
    ( cd "${srcdir}" && PREFIX="${pkgdir}" PYTHON=python3 bash ./install-archinstall-plugin.sh )

    find "${pkgdir}" -name '__pycache__' -type d -prune -exec rm -rf {} + 2>/dev/null || true
    find "${pkgdir}" -name '*.pyc' -delete 2>/dev/null || true

    install -Dm0644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
