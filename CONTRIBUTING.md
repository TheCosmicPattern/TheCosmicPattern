# Contribute a case, a proof or a repair

[Open work across repositories](https://github.com/users/TheCosmicPattern/projects/2/views/2) · [Who's working on what](https://github.com/users/TheCosmicPattern/projects/2/views/3) · [Share a new example or problem](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/new?template=example.yml)

**No checkout needed.** Pick an issue and follow its example. A comment with the exact input, what you expected, what happened and a link to the passage can settle a concrete question. If the work is already underway, try an independent case or review the proposed change.

For example, [a keyboard question](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/13) led to [a working prediction tool](https://github.com/TheCosmicPattern/TheCosmicPattern/pull/15). Try [Digits & gaps](https://thecosmicpattern.github.io/TheCosmicPattern/#allReductions) at 3, then at 8. Why does a remainder vanish in both cases? [Share an explanation](https://github.com/TheCosmicPattern/TheCosmicPattern/issues/16).

## Send a change

Use a branch in a fork of the repository containing the proof or program. Follow its local instructions. In this repository, edit the [experiment](docs/index.html), [worked reasoning](RESEARCH.md) or [Atlas](ATLAS.md) where the result is used. Show a case that works and one that would catch the mistake. Keep assumptions, limitations and attribution with the result.

Run these from a full clone of this repository with Python 3.12. The first command compares earlier Git revisions. If you changed the Atlas, identify the changed passages and update [their audit](ATLAS_AUDIT.md) with the comparison.

```sh
python3 -B tools/check_atlas_audit.py
python3 -BO tools/check_interface_join.py
python3 -B tools/check_relational_returns.py
```

Open a pull request against `main`. Link the task, include the checks and explain what remains unresolved. Use `Closes #13` only for a complete fix and `Refs #5` for the wider question. Put review history and [run links](https://github.com/TheCosmicPattern/TheCosmicPattern/actions/workflows/atlas.yml) in GitHub. Share only public evidence.
