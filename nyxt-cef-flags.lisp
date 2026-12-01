# Chromium switches baked into the CEF command line at BUILD time.
# One switch per line. '#' starts a comment. Blank lines ignored.
# Multiple --disable-features / --enable-features values are merged into a
# single switch automatically (Chromium keeps only the last duplicate switch).
# Edit this file and rebuild to change.

# UI: traditional always-visible scrollbars (fixes missing horizontal bar)
--disable-features=OverlayScrollbar

# Privacy: stop form-structure uploads to content-autofill.googleapis.com
--disable-features=AutofillServerCommunication

# Privacy: no speculative DNS resolution of links on the page (unverified)
--dns-prefetch-disable