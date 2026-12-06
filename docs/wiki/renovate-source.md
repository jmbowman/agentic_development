# Reading the pinned Renovate's source

Renovate's docs don't always say how a manager parses a file or which tool version it runs, so this repo's design notes and tool feedback cite its compiled source. This page says where that source is in the Renovate that `mise.toml` pins, and how to search it without noise. Tried on Linux x86-64 with Renovate 45.12.1, installed by mise's npm backend, on 2026-12-05.

## Finding it

mise installs the npm package under a long, versioned path, so don't guess it: start from the binary mise resolves and search for the `dist` directory.

```bash
root="$(dirname "$(dirname "$(readlink -f "$(mise which renovate)")")")"
dist="$(find "$root" -path '*node_modules/renovate/dist' -type d | head -1)"
```

With Renovate 45.12.1 the directory is `node_modules/.mise/renovate@45.12.1_<peer versions>/node_modules/renovate/dist` under mise's install directory for `npm-renovate`. Shell variables don't carry from one tool call to the next, so an agent repeats the `find` in each command that needs `$dist`.

## Where things are

- **Managers:** `$dist/modules/manager/<manager>/`, as `extract.js`, `schema.js`, `artifacts.js` and so on, not `$dist/manager/`.
- **Helpers shared by managers:** `$dist/modules/manager/util.js`, such as `resolveToolConstraint`, which picks the tool version a manager's artifact step runs.
- **mise tool names:** the mise manager looks a tool up in `$dist/modules/manager/asdf/upgradeable-tooling.js` before `$dist/data/mise-registry.json.js`, so a search of `manager/mise/` for a tool's name finds nothing. The entry it finds sets the datasource and, by leaving out `depName`, keeps the tool's key (`apm`) as the dependency name that package rules match.
- **A definition and its call can be in different files:** the mise manager applies its shared tool constraints in `extract.js` but defines them in `constraints.js`.

The source on Renovate's main branch is TypeScript under `lib/`, at the same paths with `lib/` for `dist/` and `.ts` for `.js`; `gh api 'repos/renovatebot/renovate/contents/lib/modules/manager/<manager>/<file>.ts?ref=main' -q .content | base64 -d` reads one file without cloning.

## Searching it

Each `.js` file has a `.js.map` beside it that embeds the whole TypeScript source on one line, so a plain `grep -r` match there floods the output. Search the `.js` files only:

```bash
grep -rn --include='*.js' 'resolveToolConstraint' "$dist/modules/manager"
```
