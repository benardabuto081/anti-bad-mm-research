# 0001: Use the official starter kit as a pinned external checkout
The kit is cloned into `external/` at a fixed commit, not vendored or edited. Task definitions
and the WAG baseline come from it. This keeps one source of truth and makes upstream changes
visible. Updating the pin is a deliberate commit.
