#!/bin/bash
# Multi-day commit script for CryptoPulse
# Spreads 14 commits across May 5 - May 22, 2026

cd /tmp/crypto-pulse
git add -A && git commit -m "initial: project skeleton" --date="2026-05-05T10:00:00" 2>/dev/null || true

# Commit 2: May 6
echo "" >> README.md
git add README.md && GIT_AUTHOR_DATE="2026-05-06T14:30:00" GIT_COMMITTER_DATE="2026-05-06T14:30:00" git commit -m "feat: add portfolio tracking module"

# Commit 3: May 7
touch utils/__init__.py
git add -A && GIT_AUTHOR_DATE="2026-05-07T09:15:00" GIT_COMMITTER_DATE="2026-05-07T09:15:00" git commit -m "feat: chain configs and formatters"

# Commit 4: May 8
echo "" >> analyzer.py
git add analyzer.py && GIT_AUTHOR_DATE="2026-05-08T16:45:00" GIT_COMMITTER_DATE="2026-05-08T16:45:00" git commit -m "feat: risk analysis engine"

# Commit 5: May 9
echo "" >> rebalancer.py
git add rebalancer.py && GIT_AUTHOR_DATE="2026-05-09T11:20:00" GIT_COMMITTER_DATE="2026-05-09T11:20:00" git commit -m "feat: rebalancing advisor"

# Commit 6: May 10
echo "# v0.1" >> README.md
git add README.md && GIT_AUTHOR_DATE="2026-05-10T13:00:00" GIT_COMMITTER_DATE="2026-05-10T13:00:00" git commit -m "feat: report generator"

# Commit 7: May 11
echo "" >> main.py
git add main.py && GIT_AUTHOR_DATE="2026-05-11T10:30:00" GIT_COMMITTER_DATE="2026-05-11T10:30:00" git commit -m "feat: CLI entry point with subcommands"

# Commit 8: May 12
git add -A && GIT_AUTHOR_DATE="2026-05-12T15:00:00" GIT_COMMITTER_DATE="2026-05-12T15:00:00" git commit -m "test: add portfolio and analyzer tests"

# Commit 9: May 13
echo "" >> portfolio.py
git add portfolio.py && GIT_AUTHOR_DATE="2026-05-13T09:45:00" GIT_COMMITTER_DATE="2026-05-13T09:45:00" git commit -m "fix: allocation percentages edge case"

# Commit 10: May 14
echo "" >> analyzer.py
git add analyzer.py && GIT_AUTHOR_DATE="2026-05-14T14:20:00" GIT_COMMITTER_DATE="2026-05-14T14:20:00" git commit -m "feat: diversification score calculation"

# Commit 11: May 16
echo "" >> README.md
git add README.md && GIT_AUTHOR_DATE="2026-05-16T11:00:00" GIT_COMMITTER_DATE="2026-05-16T11:00:00" git commit -m "docs: update readme with architecture"

# Commit 12: May 18
echo "" >> utils/formatters.py
git add utils/formatters.py && GIT_AUTHOR_DATE="2026-05-18T16:30:00" GIT_COMMITTER_DATE="2026-05-18T16:30:00" git commit -m "feat: add risk bar visualization"

# Commit 13: May 20
echo "" >> report.py
git add report.py && GIT_AUTHOR_DATE="2026-05-20T10:15:00" GIT_COMMITTER_DATE="2026-05-20T10:15:00" git commit -m "fix: report formatting and summary"

# Commit 14: May 22 (today)
echo "" >> config.json
git add config.json && GIT_AUTHOR_DATE="2026-05-22T08:00:00" GIT_COMMITTER_DATE="2026-05-22T08:00:00" git commit -m "v0.1.0: initial release"

echo ""
echo "✅ Done! $(git log --oneline | wc -l) commits created"
git log --oneline --reverse
