pkgname=ktls-utils
pkgver=1.5.0
pkgrel=1
pkgdesc="TLS Handshake Daemon (tlshd) for NFSv4, NVMe-oF, and other in-kernel TLS consumers"
url="https://github.com/linux-nfs/ktls-utils"
license=(GPL-2.0-only)
arch=(x86_64)
depends=(
  glib2
  gnutls
  keyutils          # libkeyutils.so
  libnl             # libnl-3.so libnl-genl-3.so
  libyaml           # for --enable-session-tags, requires new kernel
  # Not enabled because it seems that we lack libdane.pc (gnutls-dane)
  # (and also because I don't want all of Unbound installed)
  #unbound           # for libunbound in --enable-dane
)
makedepends=(gcc git make pkg-config)
provides=(tlshd=$pkgver)
source=("git+https://github.com/linux-nfs/ktls-utils#tag=ktls-utils-$pkgver?signed")
sha256sums=('af913304fc17a7e3d438f903703f22c8f8058e463225db4806857974dcb41e25')
validpgpkeys=(
  '28B2E5B01286DF243CF23EFE336AB3336F667F97'  # Chuck Lever
)
install=$pkgname.install
backup=(etc/tlshd/config)

prepare() {
  cd $pkgname
  autoreconf -f -i
}

build() {
  cd $pkgname
  ./configure \
    --prefix=/usr             \
    --sbindir=/usr/bin        \
    --sysconfdir=/etc         \
    --with-systemd            \
    --enable-session-tags     \
    ;
  make
}

package() {
  cd $pkgname
  make DESTDIR="$pkgdir" install

  # tlshd is a daemon, not a user-facing command, so I'm very much tempted to
  # place it in /usr/lib(exec) in order to declutter $PATH tab-completion.
  #mkdir -p "$pkgdir"/usr/lib/ktls-utils
  #mv "$pkgdir"/usr/{bin,lib/ktls-utils}/tlshd
  # ...or just, --sbindir=/usr/lib ??

  # Fix non-templated units to match ${sbindir}.
  sed -i 's,/usr/sbin/,/usr/bin/,g' "$pkgdir"/usr/lib/systemd/system/tlshd.service
  sed -i 's,/usr/sbin/,/usr/bin/,g' "$pkgdir"/usr/share/man/man8/tlshd.8

  mkdir "$pkgdir"/usr/lib/systemd/system/tlshd.service.d

  # As packaged, the unit installs into remote-fs.target which is a "client"
  # target (and could, theoretically, be disabled on a server); although it
  # works, it's better to have nfs-server explicitly depend on tlshd.
  cat > "$pkgdir"/usr/lib/systemd/system/tlshd.service.d/20-nfsserver.conf <<!
[Install]
WantedBy=nfs-server.service
WantedBy=nfsv4-server.service
!

  # Add support for 'systemctl reload'.
  cat > "$pkgdir"/usr/lib/systemd/system/tlshd.service.d/20-reload.conf <<!
[Service]
ExecReload=/usr/bin/kill -HUP \$MAINPID
!
}

# vim: ft=sh:ts=2:sw=2:et
