branch_local := master
branch_remote := master
remote := aur

upstream := https://github.com/dagucloud/dagu.git
version_regexp := v\K[0-9]+\.[0-9]+\.[0-9]+$$
update_check = git ls-remote --tags --refs $(upstream) | grep -Po '.*refs/tags/$(version_regexp)' | sort -V | tail -n1
VERSION = $(shell cat .version 2>/dev/null)

.PHONY: upload commit update_version

default: update_version .SRCINFO

upload: commit
	git push $(remote) $(branch_local):$(branch_remote)

commit: .SRCINFO
	git commit -am "$(VERSION)"

.SRCINFO: PKGBUILD
	makepkg --printsrcinfo > $@

dagu.service: dagu.service.in
	m4 -DSCOPE=system $< > $@

dagu-user.service: dagu.service.in
	m4 -DSCOPE=user $< > $@

PKGBUILD: PKGBUILD.in .version dagu.service dagu-user.service dagu.sysusers dagu.tmpfiles
	m4 $< > $@
	updpkgsums $@

update_version: NEW_VERSION = $(shell $(update_check))
update_version: OLD_VERSION = $(or $(VERSION),$(shell sed -n 's/^pkgver=//p' PKGBUILD 2>/dev/null))
update_version:
	@new="$(NEW_VERSION)"; old="$(OLD_VERSION)"; \
	if [ -n "$$new" ] && [ "$$new" != "$(VERSION)" ]; then \
	  echo "$$new" > .version; \
	  if [ -n "$$old" ] && [ "$$new" != "$$old" ]; then \
	    sed -i -E 's/^pkgrel=[0-9]+/pkgrel=1/' PKGBUILD.in; \
	  fi; \
	  echo "New version: $$new"; \
	fi

# vim: set noexpandtab:
