# Maintainer: Romain Gallet <gr211 at users.noreply.github.com>
pkgbase=sabnzbd-docker
pkgname=sabnzbd-podman
pkgver=0.6
pkgrel=2
pkgdesc='Run SABnzbd, NZBHydra2 and Sonarr as Podman user services'
url="https://github.com/grumlimited/sabnzbd-docker"
arch=('any')
license=('GPL-3.0-or-later')
depends=('podman')
conflicts=('sabnzbd-docker')
install=sabnzbd-podman.install
source=(sabnzbd.container nzbhydra2.container sonarr.container nzb.network
        sabnzbd-podman@.target podman-sabnzbd.env.example check-config Readme-podman.md)

package() {
    local dest="${pkgdir}/usr/share/${pkgname}"
    install -Dm644 -t "${pkgdir}/usr/share/containers/systemd/users" \
        sabnzbd.container nzbhydra2.container sonarr.container nzb.network
    install -Dm644 -t "${pkgdir}/usr/lib/systemd/user" sabnzbd-podman@.target
    install -Dm644 -t "$dest" podman-sabnzbd.env.example
    install -Dm755 -t "${pkgdir}/usr/lib/${pkgname}" check-config
    install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" Readme-podman.md
}
sha256sums=('1679feac6a2e7b9e3f6f51d279ec04acf8a9cd237723ac889e78bf13140ab7ed'
            '35c6bb297f8c988dc54d755b1a7d62e7539d71836f31a4ae9c56a2504c6e16dc'
            '2c931528fd8c8027a22ec1a42bbe1b4c7b8bc10ed0dd4fedae27d28662d32bc3'
            '5bb14d93c1c8d78bc2c2098db5f9853383170593b9c217a97fba9a299b63bd6b'
            '25633d945165b0500e4878976e0313a1442b5da6c64a983161f40d1b44929aca'
            'e3d131dc8812fafcaa796a7299c10f9df0ca3945da595f10819d5fc5218ee112'
            '4c7bfc3e805bf6f053ac9acaa0c7d8a0c1ba9450ab34fe0ee3f9a31da29693c5'
            '4c334d8f76e4af46fe4c0905a2909fbd55d5801366a0b0f7ba6691206f7fb9f7')
