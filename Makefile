.PHONY: install uninstall test

PREFIX ?= /usr/local
BINDIR = $(PREFIX)/bin

install:
	@echo "Installing SHIELD-Intelligence Cleaner (shield-cleaner) to $(BINDIR)..."
	install -Dm755 shield-cleaner.sh $(DESTDIR)$(BINDIR)/shield-cleaner
	@echo "Installation complete! Run 'shield-cleaner' to start. By SHIELD Intelligence - https://shieldintelligence.in"

uninstall:
	@echo "Uninstalling SHIELD-Intelligence Cleaner (shield-cleaner)..."
	rm -f $(DESTDIR)$(BINDIR)/shield-cleaner
	@echo "Uninstall complete."

test:
	@echo "Running dry-run test..."
	./shield-cleaner.sh -d -v
	@echo "Test complete."

local-install:
	@echo "Installing SHIELD-Intelligence Cleaner locally to ~/.local/bin..."
	install -Dm755 shield-cleaner.sh ~/.local/bin/shield-cleaner
	@echo "Local installation complete! By SHIELD Intelligence - https://shieldintelligence.in"
	@echo "Make sure ~/.local/bin is in your PATH"

clean:
	@echo "Cleaning build artifacts..."
	rm -f *.tar.gz *.sig *.pkg.tar.*
	@echo "Clean complete."
