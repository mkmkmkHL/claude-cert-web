# Vendored archive: vkorost / claude-certified-developer-guide

- Upstream: https://github.com/vkorost/claude-certified-developer-guide
- Snapshot: upstream commit `0ece959`, the last state published under **CC BY-NC-SA 4.0** (the `LICENSE` next to this file is that licence, copied with the chapters).
- Archived into this repository on 2026-12-14.

Since that commit the author took the repository private and relicensed the work to *All rights reserved*. Nothing is pulled from upstream any more: the `sync-upstream` workflow on the private mirror is disabled and `build.sh` does not clone this source. These 28 chapters are a frozen historical snapshot kept by the site owner, credited as the author of the text.

**Takedown:** remove `vendor/vkorost/`, the `vk_groups()` wiring in `build/build.py` (`vk = vk_groups()`, the `vkorost/` src_specs entry, the nav block in `nav_html`) and the Sources card in `build/home_body.html`, then delete the `claude-cert-vkorost-developer-guide` mirror.
