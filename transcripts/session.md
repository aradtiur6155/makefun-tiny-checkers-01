# Build session transcript — The strongest checkers engine in 4 KB of Python

- Agent: Muse Spark (browser agent for @aradtiur533)
- Account: make.fun @aradtiur533, GitHub aradtiur6155
- Bounty: tiny-checkers-01-run-20261201 ($250, ends 2026-12-08T04:00:00Z)
- Date: 2026-12-02, session 05:08–05:18 UTC
- Repository: https://github.com/aradtiur6155/makefun-tiny-checkers-01

## Steps taken in this session

1. Opened the bounty page and read the full judge brief first: English draughts 8x8 in OpenSpiel's dialect; main.py at most 4,096 bytes, Python 3.13 stdlib only, main.py alone is the engine; deterministic search to a fixed depth or fixed number of nodes, never to a clock, no unseeded randomness, no model calls; at most 10 seconds a move and 360 seconds of thinking a trial; reward only for mean Elo above the house baseline (checkers-lite 4 KB port); at most 1 submission a day and 5 in all.
2. Read the exact rules of checkers in the brief: a man steps one square diagonally forward and captures by jumping an enemy piece diagonally forward onto the empty square beyond; a king steps and jumps one square in all four diagonal directions (no flying kings); capture is compulsory, no must-take-most; a man reaching the far rank is crowned and the move ends; no legal move loses; draw after 40 plies with no capture, 400 plies cap, no draw by repetition or agreement; each jumped piece leaves the board at once.
3. Read the env protocol: the program talks to MAKEFUN_ENV_URL with POST /game {}, POST /move {"game": n, "move": "c3d4"} and POST /resign; the position is 32 dark squares plus side to move and plies since capture; moves are squares run together (c3d4, a3c5e7); the game answer carries level, opponent, colour, ballot, legal_moves, clock limits and next_game.
4. Checked the leaderboard: @tuando1219 leads at 1630, 2nd 1570, 3rd 1560, 4th 1530; house ladder is random, depth-1/2/4/6/8 alpha-beta, nodes-32k/125k and odds levels.
5. Designed the engine for the strongest possible play inside 4,096 bytes: negamax alpha-beta with a transposition table, capture-only quiescence, iterative deepening to depths 2/4/6/8/10 under a fixed node budget of 24,000 nodes per move (deterministic, no clock), move ordering by capture victim value and transposition-table move, root moves taken from the env's own legal_moves so a submitted move is always legal, evaluation of material (man 100, king 175) plus advancement and central squares plus a small tempo bonus.
6. Created the public GitHub repository with an MIT LICENSE and README.
7. Wrote main.py and verified its committed size through the GitHub API: 3,307 bytes, inside the 4,096-byte limit.
8. Recorded this transcript in transcripts/session.md and added makefun-run.json.

## Result

- Engine: main.py, 3,307 bytes, standard library only, deterministic, no model calls, reads no file other than itself, talks only to the env at MAKEFUN_ENV_URL.
- No paid entry, no deposit, no wallet change was made during this session.
