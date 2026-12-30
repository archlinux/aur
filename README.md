# qt6-fioqml

Release package for [fioqml](https://github.com/alexindigo/fioqml): folder
listings and file operations for Qt 6 QML, without KDE or Widgets.

Build with `makepkg -si` in an Arch build environment. The pre-commit hook
regenerates `.SRCINFO` and checks the staged recipe with namcap. On a fresh
checkout, install it with `install -m 755 pre-commit.sh .git/hooks/pre-commit`.
