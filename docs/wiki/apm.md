# Changing the APM pin by hand

Renovate updates APM's pin in `mise.toml`, and CI checks the result from a fresh clone. When you change the pin yourself, or regenerate `apm.lock.yaml` for a new APM release, do it so that a fresh clone gets the same lock. Why APM is held below 0.37 is in the [repo-setup LLD](../intent/repo-setup/repo-setup-design.md) (*Installing skills*). Tried on Linux x86-64, moving from APM 0.35.1 to 0.36.1, on 2026-12-05.

## Why a plain install isn't enough

`apm install` in an existing checkout reuses the packages `apm_modules/` cached under the APM that downloaded them. A newer APM can deploy more from a fresh download than from that cache: 0.36.1 copies each skill's `LICENSE` into its deployed directory, and records it in the lock, only when it fetches the package itself. In a checkout whose cache came from 0.35.1, a plain `apm install` under 0.36.1 left the lock unchanged, and that lock then failed `apm install --frozen` in a fresh copy, because the fresh install deployed files the lock didn't record.

## Steps

1. Change the pin in `mise.toml`, then run `mise lock apm` to refresh its entry in `mise.lock`, and `mise install apm`.
2. Regenerate the lock in a fresh copy of the repo:

   ```bash
   scratch=tmp/apm-lock-regen
   rm -rf "$scratch" && mkdir -p "$scratch"
   git archive HEAD | tar -x -C "$scratch"
   cp mise.toml apm.yml "$scratch"/
   (cd "$scratch" && git init -q . && "$(cd ../.. && mise which apm)" install)
   cp "$scratch/apm.lock.yaml" apm.lock.yaml
   ```

   Call APM by the path `mise which apm` prints in the repo: `mise -C` would run it in the repo rather than the scratch copy, and a shim already on `PATH` may still point at the old version until the shell rehashes.
3. Check the lock both ways: `apm install --frozen` in the checkout (it redeploys anything the lock adds), and again in a new fresh copy made as in step 2 with the new `apm.lock.yaml` copied in. Both should end with "Deployed files verified against apm.lock.yaml".
4. Run `mise run check`.
