# Icons the canvas tests use, kept so the tests need no network

GitHub's raw file server refused these icons with "503 Backend.max_conn reached" for more than a minute on PR #575's and
PR #579's CI (25 December 2026), so tests that draw them failed though nothing they test had changed. These nine files
are the exact downloads (named as BIE's asset cache names them, `bie/toolbox/sources.cached`); `tests/icon_seed.py` puts
them in the cache before those tests run (the canvas director's and the coverage tests too, after PR #579's
CI hit the same 503 on 26 December 2026; the factory icon `1f3ed` was added then). BIE itself still fetches icons from the pinned tags (`bie/toolbox/icons.py`).

- `icon-twemoji-v16.0.1-tw-*.svg`: Twemoji graphics by Twitter, Inc and other contributors, CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/), from https://github.com/jdecked/twemoji at tag v16.0.1.
- `icon-fontawesome-free-7.3.1-fa-solid-*.svg`: Font Awesome Free by Fonticons, Inc., CC BY 4.0, from
  https://github.com/FortAwesome/Font-Awesome at tag 7.3.1.
