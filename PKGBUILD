# Maintainer: Robert Zhou <meep dot aur at meepzh dot com>

# Rez currently supports Python 3.8 through 3.13, but not Arch's official 3.14 build.
# https://rez.readthedocs.io/en/stable/installation.html
# Change _pyver below to build against a different AUR python3xx package.
_pyver=3.13

pkgname=rez
pkgver=3.5.0
pkgrel=1
pkgdesc='An integrated package configuration, build and deployment system for software'
arch=('any')
url='https://github.com/AcademySoftwareFoundation/rez'
license=('Apache-2.0')
depends=("python${_pyver//./}")
optdepends=('bash-completion: command-line autocomplete with bash'
            'cmake: alternative build system')
source=("$pkgname-$pkgver.tar.gz::https://github.com/AcademySoftwareFoundation/rez/archive/refs/tags/$pkgver.tar.gz")
b2sums=('b764f3c68bf4186613bc92a4615256b1eac1ec58675e3844d2a00fd11497084bcab674e13841a19c160f59beb2fe239fe74f3eb2f7ca24d3a04d9bdc9e10f461')

options=(!strip)

prepare() {
    # Adjust output to show that suggestions have been taken
    sed -i 's/^\( *\)\(print(dest_bin_dir)\)/\0\n\1print("[\\033[34mnotice\\033[0m] The PKGBUILD does this for you.")/' "$srcdir/$pkgname-$pkgver/install.py"
    sed -i 's/^\( *\)\(    print(completion_path)\)/\0\n\1print("[\\033[34mnotice\\033[0m] The PKGBUILD does this for you.")/' "$srcdir/$pkgname-$pkgver/install.py"
}

package() {
    # Install
    "python$_pyver" "rez-$pkgver/install.py" -v "$pkgdir/opt/$pkgname"

    # Strip $pkgdir references from the venv
    find "$pkgdir" -type f -not -name "*.pyc" -exec sed -i "s|$pkgdir||g" {} +
    "python$_pyver" -m compileall -q -f -s "$pkgdir" "$pkgdir/opt/$pkgname"
    sed -i 's|"file:///.*"|"https://aur.archlinux.org/packages/'"$pkgname"'"|' "$pkgdir/opt/$pkgname/lib/python$_pyver/site-packages/$pkgname-$pkgver.dist-info/direct_url.json"

    # Add to PATH
    mkdir -p "$pkgdir/etc/profile.d"
    echo "set path=(\$path /opt/$pkgname/bin/$pkgname)" >> "$pkgdir/etc/profile.d/$pkgname.csh"
    printf '%s\n' "PATH=\$PATH:/opt/$pkgname/bin/$pkgname" 'export PATH' >> "$pkgdir/etc/profile.d/$pkgname.sh"

    # Create these directories separately to avoid clogging up install's verbose output
    mkdir -p "$pkgdir/usr/share/bash-completion/completions"
    mkdir -p "$pkgdir/usr/share/zsh/site-functions"

    # Move autocompletion files
    install -vm644 "$pkgdir/opt/$pkgname/completion/complete.csh" "$pkgdir/etc/profile.d/$pkgname-complete.csh"
    install -vm644 "$pkgdir/opt/$pkgname/completion/complete.sh" "$pkgdir/usr/share/bash-completion/completions/$pkgname"
    install -vm644 "$pkgdir/opt/$pkgname/completion/complete.zsh" "$pkgdir/usr/share/zsh/site-functions/_$pkgname"
    rm "$pkgdir/opt/$pkgname/completion/complete."{csh,sh,zsh}
}

