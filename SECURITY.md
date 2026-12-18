# Security and privacy

Use a clean virtual environment with CPython 3.11 or newer and Node.js 20 or newer. Install with `python -m pip install --require-hashes -r requirements.txt`. The lock covers direct and transitive Python packages. pip selects a compatible binary wheel and checks its SHA-256 digest. If no wheel matches, choose a supported interpreter and operating system. Keep native tools and system libraries updated separately.

Keep drawings, credentials and build results outside the repository. Generated folders contain a local ignore rule. Git ignores affect untracked files only. Review staged files and avoid forced additions. A published tour discloses room shapes, camera positions and paths. Share only reviewed demos.

Before a release, enable email privacy and push protection in GitHub settings. Use the exact GitHub noreply address from your account settings for local commits. Verify author and committer with `git log -1 --format="%ae %ce"` before pushing. Check any third-party integration separately.

## Maintainers

1. Resolve in a clean workspace using `uv pip compile --universal --python-version 3.11 --generate-hashes --no-header requirements.in -o candidate.txt`. Preserve the two pip security options when replacing the lock body. Inspect package names, markers, wheels and advisories.
2. Install the lock in each supported environment. Run `python -m pip check`, `pip-audit -r requirements.txt` from a separate audit environment, `python scripts/test.py` and the example build. Test ignored paths with `python scripts/check_privacy.py` in the repository.
3. Refresh embedded files, the installable ZIP and checksums with `python scripts/package_skill.py` from the repository root. Confirm the manifest from a clean checkout with `sha256sum -c SHA256SUMS.txt` on Linux. The manifest intentionally excludes itself. Digests verify integrity relative to a trusted revision.
