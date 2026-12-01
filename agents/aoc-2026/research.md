# Advent of Code 2026: Participation and Repo Setup Research

Research date: 2026-12-01. Every claim below cites the primary page it was verified against. Advent of Code pages were each fetched once on that date. Community tooling claims come from the official GitHub READMEs, docs.rs pages, and repository source files cited inline. No credentials appear in this file.

## Facts

- Advent of Code 2026 exists and is live now; Day 1 unlocked on December 1, 2026. (https://adventofcode.com/, https://adventofcode.com/2026)
- The event runs 12 days (December 1 to December 12), not 25. 2 stars per day, 24 stars total. (https://adventofcode.com/2026/stats, https://adventofcode.com/2026/day/1)
- Puzzles unlock at midnight US Eastern (EST, UTC-5), which is 05:00 UTC. (https://adventofcode.com/2026/about)
- Sign in is OAuth only: GitHub, Google, Twitter, or Reddit. No email or password accounts. (https://adventofcode.com/2026/auth/login)
- There is no official repository, template, or API to clone. The site serves only HTML pages, a personalized input endpoint, an answer POST endpoint, personal stats, and a private leaderboard JSON feed. (all site pages reviewed; see the Official Repos section)
- There is no global leaderboard in 2026. Private leaderboards are the competitive venue. (https://adventofcode.com/2026/about, https://adventofcode.com/2026/leaderboard/private)
- Recommended setup: a fresh personal repository, inputs and session cookie excluded from it, plus a helper tool that fetches each input once and caches it. The de facto standard helper for Python is advent-of-code-data (`aocd`). (https://github.com/wimglenn/advent-of-code-data)

## Event Basics

- The homepage lists 2026 as the current event and the calendar shows Day 1 unlocked. (https://adventofcode.com/, https://adventofcode.com/2026)
- Start date and unlock hour, in the site's own words: "Why do the puzzles unlock at midnight EST/UTC-5? Because that's when I can consistently be available to make sure everything is working. I also have a family, a day job, and even need sleep occasionally. If you can't participate at midnight, that's not a problem; if you want to race, many people use private leaderboards to compete with people in their area." (https://adventofcode.com/2026/about). Midnight EST is 05:00 UTC.
- The schedule changed from the historical 25 days. The FAQ states: "It takes a ton of my free time every year to run Advent of Code, and building the puzzles accounts for the majority of that time. After keeping a consistent schedule for ten years(!), I needed a change. The puzzles still start on December 1st so that the day numbers make sense (Day 1 = Dec 1), and puzzles come out every day (ending mid-December)." (https://adventofcode.com/2026/about)
- Day count for 2026 is 12. Four primary indicators:
  - The 2026 stats page enumerates exactly 12 day rows (12 down to 1). (https://adventofcode.com/2026/stats)
  - The Day 1 story sets the deadline: "To save Christmas, the Elves need you to return with the supplies they need by December 12th." (https://adventofcode.com/2026/day/1)
  - The FAQ says puzzles end mid-December, quoted above. (https://adventofcode.com/2026/about)
  - The `aocd` source treats day 12 as the final day for 2025 and later events (`_is_final_day` returns `self.day == 12` when `self.year >= 2025`) and caps stars at 24 (`max_stars = 50 if self.year < 2025 else 24`). (https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py)
- Community reporting from December 2025 corroborates that the 2025 edition was the first 12 day event and that the change persists into 2026. (https://www.resetera.com/threads/advent-of-code-2025-when-you-wish-upon-a.1368820/, https://gathering.tweakers.net/forum/list_messages/2348714)
- Star mechanics, from the Day 1 page: "Two puzzles will be made available on each day; the second puzzle is unlocked when you complete the first. Each puzzle grants one star." (https://adventofcode.com/2026/day/1)
- Solution size guidance: "every problem has a solution that completes in at most 15 seconds on ten-year-old hardware." (https://adventofcode.com/2026/about)
- Event history: the events page lists every event from 2015 through 2026. (https://adventofcode.com/2026/events)
- Scale at research time: the stats page showed 39,785 users with both Day 1 stars and 2,013 with one star, and explains: "Gold indicates users that have completed both parts of a puzzle, while silver indicates users that have completed only the first half. Each * or * represents up to 1100 users." The page updates every few minutes. (https://adventofcode.com/2026/stats)

## Sign In

- Authentication is OAuth through 4 providers. The site states: "To play, please identify yourself via one of these services: [GitHub] [Google] [Twitter] [Reddit] - [How Does Auth Work?]". The provider endpoints are https://adventofcode.com/auth/github, https://adventofcode.com/auth/google, https://adventofcode.com/auth/twitter, and https://adventofcode.com/auth/reddit. The login entry point is https://adventofcode.com/2026/auth/login. (https://adventofcode.com/2026/day/1, https://adventofcode.com/2026/auth/login)
- The auth FAQ, in full: "Advent of Code uses OAuth to confirm your identity through other services. When you log in, you only ever give your credentials to that service - never to Advent of Code. Then, the service you use tells the Advent of Code servers that you're really you. In general, this reveals no information about you beyond what is already public; here are examples from Reddit and GitHub. Advent of Code will remember your unique ID, names, URL, and image from the service you use to authenticate." (https://adventofcode.com/2026/about)
- Logging in stores a `session` cookie in the browser. This cookie is the single credential for all authenticated site behavior, including the input endpoint and answer submission. Tools send it as the header `Cookie: session=<token>`. (aocd source: https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/utils.py; aoc-cli source: https://github.com/scarvalhojr/aoc-cli/blob/main/aoc-client/src/lib.rs)
- Your account settings page is https://adventofcode.com/settings. The `aocd` source uses it to validate tokens and to derive a stable owner identity of the form authprovider.username.userid, because tokens expire but that identity does not. (https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py)

## Native Flow

The manual flow on the site itself:

1. Log in with one OAuth provider. (https://adventofcode.com/2026/auth/login)
2. Read the day's puzzle at `https://adventofcode.com/2026/day/N`. Puzzle prose is readable without logging in; the answer form is replaced by a login prompt for anonymous visitors. (verified on https://adventofcode.com/2026/day/1)
3. Download the personalized input from `https://adventofcode.com/2026/day/N/input`. The endpoint requires the session cookie; an anonymous request is rejected (observed HTTP 400 on 2026-12-01). The `aocd` project's own instructions state: "Puzzle inputs differ by user. For this reason, you can't get your data with an unauthenticated request." (https://github.com/wimglenn/advent-of-code-wim/issues/1)
4. Solve part 1, then submit. Submission is a form POST to `https://adventofcode.com/2026/day/N/answer` with exactly two fields: `level` (1 for part 1, 2 for part 2) and `answer` (the value as a string). Verified in two independent tool sources:
   - `aocd` builds `fields = {"level": level, "answer": value}` with `level = {"a": "1", "b": "2"}[part]` and POSTs to `self.url + "/answer"` where the base URL is `https://adventofcode.com/{year}/day/{day}`. (https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py)
   - `aoc-cli` POSTs the body `level={part}&answer={answer}` with content type `application/x-www-form-urlencoded` to `https://adventofcode.com/{year}/day/{day}/answer`. (https://github.com/scarvalhojr/aoc-cli/blob/main/aoc-client/src/lib.rs)
5. The server responds in the page body. A correct answer grants the star and unlocks part 2. A wrong answer triggers a cooldown; a real server response reproduced in the `aocd` README reads: "That's not the right answer; your answer is too high. If you're stuck, there are some general tips on the about page, or you can ask for hints on the subreddit. Please wait one minute before trying again. (You guessed 299.)" (https://github.com/wimglenn/advent-of-code-data)
6. Eric Wastl describes the lockout behavior: "It makes you wait a minute for the first few wrong answers at least. And that's mostly to avoid people spamming the server or building tools that will just like automatically submit all your answers for you." (Google TechTalks, "Advent of Code: Behind the Scenes", 2021, transcript: https://exa.ai/library/podcast/s0c4p4xbdws/episode/n9f50lbrrdp)
- Workflow guidance from the site: "If you get stuck, try your solution against the *examples* given in the puzzle; you should get the same answers." (https://adventofcode.com/2026/about)

## Repo Rules

These are the site policies that directly shape a code repository and an automated workflow. Quotes are verbatim from the 2026 about page and site source.

### Inputs and puzzle text

- The binding policy for repositories, in full: "Can I copy/redistribute part of Advent of Code? Please don't. Advent of Code is free to *use*, not free to copy. If you're posting a code repository somewhere, please don't include parts of Advent of Code like the puzzle text or your inputs. If you're making a website, please don't make it look like Advent of Code or name it something similar." (https://adventofcode.com/2026/about)
- What remains yours: "You may link to or reference puzzles from Advent of Code in discussions, classes, source code, printed material, etc., even in commercial contexts. Advent of Code does not claim ownership or copyright over your solution implementation." (https://adventofcode.com/2026/about)
- Practical consequence: commit your solution code and link puzzle URLs; keep puzzle text and your personal input files out of the repository. Note that shipping inputs would not help anyone else anyway, since "Puzzle inputs differ by user." (https://github.com/wimglenn/advent-of-code-data)

### Automation

- The site's standing statement lives in an HTML comment in the source of its pages: "Please be careful with automated requests; I'm not a massive company, and I can only take so much traffic. Please be considerate so that everyone gets to play." (observed in the source of https://adventofcode.com/2026/day/1)
- The creator's throttle request, posted 2025-11-30 for the 2026 season: "Please don't make frequent automated requests - avoid sending requests more often than once every 15 minutes (900 seconds)." In the accompanying thread he confirmed this reminder is displayed at the top of every private leaderboard page, which is the endpoint people poll. (https://hachyderm.io/@ericwastl/115635807392934336, mirroring https://www.reddit.com/r/adventofcode/comments/1pa472d/reminder_please_throttle_your_aoc_traffic/)
- Identifying your client: the community tooling documents the creator's request to put contact information in the User-Agent header. The `aocrunner` README: "Starting from version 1.7.0 AoC Runner sets the correct request header as [requested](https://www.reddit.com/r/adventofcode/comments/z9dhtd/please_include_your_contact_info_in_the_useragent/) by AoC creator." `aocd` sends `User-Agent: github.com/wimglenn/advent-of-code-data v{version} by hey@wimglenn.com`. (https://github.com/caderek/aocrunner, https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/utils.py)
- Caching the input locally once is the established, tool-sanctioned behavior, and it is consistent with the requests above:
  - `aocd`: "aocd will cache puzzle inputs and answers (including incorrect guesses) clientside, to save unnecessary requests to the server." and "your puzzle inputs are associated with your user id, and will never change, they're safe to cache indefinitely." (https://github.com/wimglenn/advent-of-code-data, https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py)
  - `aocrunner`: "it downloads the input once (you can re-download it only by deleting the input file), it keeps track of your failed and successful attempts and never sends the same solution twice". (https://github.com/caderek/aocrunner)
  - `aocd` also self-throttles: it rate limits to at most 1 request per second, "implemented at the AoC author's request" (https://github.com/wimglenn/advent-of-code-data/issues/59). (https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/utils.py)
- Reading of the combined guidance: fetch each day's input once and store it locally; never refetch on every run; do not poll endpoints (leaderboard JSON is the stated target of the 15 minute guidance); identify your client with a descriptive User-Agent containing contact information.

### AI

- The about page policy, in full: "Should I use AI to solve Advent of Code puzzles? No. If you send a friend to the gym on your behalf, would you expect to get stronger? Advent of Code puzzles are designed to be interesting for humans to solve - no consideration is made for whether AI can or cannot solve a puzzle. If you want practice prompting an AI, there are almost certainly better exercises elsewhere designed with that in mind." (https://adventofcode.com/2026/about)
- Private leaderboards may set their own tooling rules: "While trying to get a fast time on a private leaderboard, may I use AI / watch streamers / check the solution threads / ask a friend for help / etc? If you are a member of any private leaderboards, you should ask the people that run them what their expectations are of their members. If you don't agree with those expectations, you should find a new private leaderboard or start your own! Private leaderboards might have rules like maximum runtime, allowed programming language, what time you can first open the puzzle, what tools you can use, or whether you have to wear a silly hat while working." (https://adventofcode.com/2026/about)

### Spoilers

- The 2026 site sets no spoiler timing rule. The two site policies that touch public posting are the copying rule above (no puzzle text or inputs in repositories) and the leaderboard data rule in the Leaderboards section.
- The site endorses the subreddit for discussion: "You can also ask for hints in the subreddit" (https://adventofcode.com/2026/about). The subreddit runs per day solution megathreads; writing published on 2026-12-01 references "the subreddit's solution megathread" as the venue for reading solutions after finishing a puzzle. (community source: https://dev.to/alanwest/advent-of-code-2026-can-you-use-ai-the-faq-says-no-and-85-quit-by-day-10-3c05)
- Posting etiquette is otherwise governed by whatever rules each community or private leaderboard sets, per the private leaderboard FAQ quoted above.

## Official Repos

- There is no official Advent of Code repository, template, or API to clone. Verified by walking the site's full navigation on 2026-12-01: the global header offers About, Events, Shop, and Log In; the event header offers Calendar, AoC++ (donations), Sponsors, Leaderboards, and Stats. No page links to an official code repository, template, or API documentation. (https://adventofcode.com/, https://adventofcode.com/2026, https://adventofcode.com/2026/events)
- The site's only data interfaces are the ones the manual flow uses: puzzle HTML pages, the personalized `/input` endpoint, the `/answer` POST, the personal stats page, and the private leaderboard JSON feed (`https://adventofcode.com/{year}/leaderboard/private/view/{id}.json`, per aoc-cli source). (https://github.com/scarvalhojr/aoc-cli/blob/main/aoc-client/src/lib.rs)
- The about page links Eric Wastl's personal GitHub account (https://github.com/topaz) and his other profiles, but no official event repository exists there; the FAQ's only repository related guidance is the copying rule quoted above. (https://adventofcode.com/2026/about)
- Project scaffolding is community territory: `aocrunner` scaffolds a JavaScript or TypeScript repository via `npx aocrunner init` (https://github.com/caderek/aocrunner); `cargo-aoc` points to a maintained example repo as a template (https://github.com/gobanos/advent-of-code-2015, linked from https://docs.rs/cargo-aoc). The community catalogue of per language tools is the archived awesome-advent-of-code list (https://github.com/Bogdanp/awesome-advent-of-code).
- Conclusion: create a fresh personal repository. Nothing official exists to clone, your inputs must stay out of it, and your solution code remains your property.

## Tooling

### Python: advent-of-code-data (aocd)

- The de facto standard Python helper: https://github.com/wimglenn/advent-of-code-data (MIT license, 669 stars at research time). Install with `pip install advent-of-code-data`. README pitch: "Speedhackers, get your puzzle data with a single import statement: `from aocd import data`". (https://github.com/wimglenn/advent-of-code-data)
- `AOC_SESSION`: export the session cookie value in the `AOC_SESSION` environment variable, or persist it in `~/.config/aocd/token`. Lookup order: environment variable first, then the token file. The README states: "**Puzzle inputs differ by user.** So export your session ID" and the `aocd-token` helper can extract the cookie from Chrome, Firefox, or Edge cookie stores (experimental, requires the extra package `browser-cookie3`). (https://github.com/wimglenn/advent-of-code-data)
- `get_data`: `from aocd import get_data; get_data(day=24, year=2015)` returns the input as a string. `from aocd import data` auto detects year and day from the importing file's path. Command line: `aocd > input.txt` saves today's data; `aocd 13 2018 > day13.txt` saves another day; `aocd 2022 5 --example` prints the example data and answers. (https://github.com/wimglenn/advent-of-code-data)
- `submit`: `from aocd import submit; submit(my_answer, part="a", day=25, year=2017)`. Part auto detection: "aocd can automatically determine if you have already completed part a or not and submit your answer for the correct part accordingly." The README warns: "**Proceed with caution!** If you submit wrong guesses, your user **WILL** get rate-limited by Eric, so don't call submit until you're fairly confident you have a correct answer!" (https://github.com/wimglenn/advent-of-code-data)
- Caching behavior: "aocd saves puzzle inputs, answers, prose, and your bad guesses to avoid hitting the AoC servers any more often than strictly necessary (this also speeds things up). All data is persisted in plain text files under `~/.config/aocd`." Override locations with `AOCD_DIR` and `AOCD_CONFIG_DIR`. It refuses to resubmit a previously wrong answer, and blocks answers provably wrong given an earlier too high or too low response. (https://github.com/wimglenn/advent-of-code-data, https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py)
- Models and extras: `Puzzle` and `User` classes (`puzzle.input_data`, `puzzle.answer_a = "1234"`), example data scraping, multi account verification via `tokens.json`, and a plugin system for your solver entry points. (https://github.com/wimglenn/advent-of-code-data)
- 2026 readiness: `aocd`'s source already encodes the new schedule (final day 12, 24 stars maximum, for 2025 and later). (https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py)
- A newer Python CLI, `elf` (https://pypi.org/project/elf/), offers the same loop (fetch and cache inputs, submit answers, pull private leaderboards) and restates the creator's guidance to include contact information in the User-Agent header.

### Rust

- `aoc-cli` (https://github.com/scarvalhojr/aoc-cli, 323 stars; `cargo install aoc-cli`): reads puzzle descriptions, downloads input (default file `input`), submits answers (`aoc submit <part 1|2> <answer>`), shows your calendar, and displays private leaderboards. Session cookie precedence: `--session-file` option, then `ADVENT_OF_CODE_SESSION` environment variable, then `~/.adventofcode.session`, then `adventofcode.session` in the OS config directory. It sends a User-Agent of repository plus version. (https://github.com/scarvalhojr/aoc-cli, https://github.com/scarvalhojr/aoc-cli/blob/main/aoc-client/src/lib.rs)
- Caveat: `aoc-cli`'s source still hardcodes the pre 2025 schedule (`LAST_PUZZLE_DAY = 25`, and its README says puzzles unlock every day between the 1st and 25th of December). Its day defaults should be checked against the 12 day 2026 calendar. (https://github.com/scarvalhojr/aoc-cli/blob/main/aoc-client/src/lib.rs)
- `cargo-aoc` (https://github.com/gobanos/cargo-aoc, docs: https://docs.rs/cargo-aoc, version 0.3.8): "Input downloading / Running your solution / Automatic benchmarking" with Criterion. Setup: `cargo aoc credentials {token}`, inputs land in `input/{year}/day{day}.txt`, solutions are tagged with `#[aoc_generator(dayX)]` and `#[aoc(dayX, part1)]` macros. (https://docs.rs/cargo-aoc)

### JavaScript and TypeScript

- `aocrunner` (https://github.com/caderek/aocrunner, 200 stars): `npx aocrunner init` scaffolds a JS or TS repository, runs solutions in watch mode, fetches input, submits from the terminal, and prevents duplicate or empty submissions to avoid the time penalty. The session key goes in a `.env` file as `AOC_SESSION_KEY`. Its automation note is quoted in the Repo Rules section. (https://github.com/caderek/aocrunner)
- Other npm options found: `advent-of-code-client` (https://www.npmjs.com/package/advent-of-code-client, fetch input, submit, response caching, but its own README says it is unmaintained) and `@jakzo/aoc` (https://www.npmjs.com/package/@jakzo/aoc, full dev loop CLI). No single dominant Go helper surfaced in the reviewed sources; the archived awesome-advent-of-code list catalogs per language options. (https://github.com/Bogdanp/awesome-advent-of-code)

### Session cookie handling

- The cookie is named `session` and is a long hex string, copied from browser developer tools after logging in. (https://github.com/scarvalhojr/aoc-cli, https://github.com/wimglenn/advent-of-code-wim/issues/1)
- Treat it as a credential. The `aoc_api` crate docs: "The cookie is the value of the `session` cookie on `adventofcode.com` while logged in... It is a credential: treat it like a password." (https://docs.rs/aoc_api/latest/aoc_api/session/struct.Session.html)
- Lifetime: no primary source reviewed documents an exact lifetime. `aocd`'s source comments say the "token might change (they expire eventually)"; a dead token produces a redirect which tools surface as an expired session error and instruct you to log in again for a fresh token ("advent of code did not accept the session cookie; it is missing, expired or invalid"). Plan for the token to stop working mid event and keep it in an environment variable or a file excluded from version control. (https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py, https://docs.rs/aoc_api/latest/src/aoc_api/error.rs.html)
- Tools default to keeping the token out of the repository: `aocd` reads it from `~/.config/aocd/token`, `aoc-cli` from a dotfile in the home directory, and scaffold generators write a `.env` plus a `.gitignore` that excludes it. (https://github.com/wimglenn/advent-of-code-data, https://github.com/scarvalhojr/aoc-cli, https://github.com/beakerandjake/advent-of-code-runner)

## Leaderboards

- No global leaderboard exists in 2026. The FAQ, in full: "What happened to the global leaderboard? The global leaderboard was one of the largest sources of stress for me, for the infrastructure, and for many users. People took things too seriously, going way outside the spirit of the contest; some people even resorted to things like DDoS attacks. Many people incorrectly concluded that they were somehow worse programmers because their own times didn't compare. What started as a fun feature in 2015 became an ever-growing problem, and so, after ten years of Advent of Code, I removed the global leaderboard. (However, I've made it so you can share a read-only view of your private leaderboard. Please don't use this feature or data to create a "new" global leaderboard.)" (https://adventofcode.com/2026/about)
- The logged out leaderboards page confirms the current state: "Advent of Code 2026 doesn't have a global leaderboard. To see private leaderboards, you need to [Log In]." (https://adventofcode.com/2026/leaderboard/private)
- What remains public: the stats page (completion counts per day, updated every few minutes; see Event Basics). Personal stats live at `https://adventofcode.com/{year}/leaderboard/self`; `aocd` parses it, and for 2025 onward it contains times only, with no rank or score columns, matching the global leaderboard removal. (https://adventofcode.com/2026/stats, https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py)
- Private leaderboard mechanics:
  - Created and joined from https://adventofcode.com/2026/leaderboard/private after logging in, via a join code consisting of the numeric board ID and a code string (format visible in `aocrunner`'s README example). (https://adventofcode.com/2026/leaderboard/private, https://github.com/caderek/aocrunner)
  - Membership cap: "Advent of Code private leaderboards are currently limited to 200 users." (https://github.com/scarvalhojr/aocleaderboard)
  - Data is served as JSON at `https://adventofcode.com/{year}/leaderboard/private/view/{leaderboard_id}.json`; a 302 response means the board does not exist or you are not a member; members carry `local_score` and per day star completion. (https://github.com/scarvalhojr/aoc-cli/blob/main/aoc-client/src/lib.rs)
  - Tools consume that feed: `aoc-cli`'s `private-leaderboard` command renders it in the terminal (https://github.com/scarvalhojr/aoc-cli).
  - Polling this JSON is exactly the traffic the creator's 15 minute throttle reminder targets; the reminder is displayed on the private leaderboard page itself. (https://hachyderm.io/@ericwastl/115635807392934336)
  - Owners set their own rules, including AI use and opening times; see the private leaderboard FAQ quote in the Repo Rules section. (https://adventofcode.com/2026/about)
- Etiquette summary: solutions belong in the subreddit's per day megathreads or spaces whose owners permit them (site sets no spoiler rule); never publish your inputs or puzzle text in a repository; do not rebuild a global leaderboard from shared views ("Please don't use this feature or data to create a "new" global leaderboard." - https://adventofcode.com/2026/about).

## Conclusions

- Create a fresh personal repository; there is no official repo, template, or API to clone. (Official Repos section)
- The repo contains your code, tests, and links to puzzle pages; it must not contain puzzle text, your inputs, or your session cookie. (Repo Rules section)
- Fetch each input once, cache it locally outside the repo or in an ignored path, and never refetch per run. (Repo Rules, Automation)
- If you automate beyond that: descriptive User-Agent with contact information, no polling, respect the 15 minute guidance for the leaderboard JSON. (Repo Rules, Automation)
- Recommended tooling: Python `aocd` (mature, 2026 schedule aware, get_data/submit with caching); Rust `aoc-cli` (verify its day defaults for the 12 day year) or `cargo-aoc`; JavaScript/TypeScript `aocrunner`. (Tooling section)
- Event shape for planning: Day 1 through Day 12, unlock at 00:00 EST (05:00 UTC) daily, 24 stars total. (Event Basics section)

## Sources

Advent of Code (fetched 2026-12-01):

- https://adventofcode.com/
- https://adventofcode.com/2026
- https://adventofcode.com/2026/about
- https://adventofcode.com/2026/auth/login
- https://adventofcode.com/2026/day/1 (page plus its HTML source comment)
- https://adventofcode.com/2026/day/1/input (endpoint behavior, anonymous)
- https://adventofcode.com/2026/events
- https://adventofcode.com/2026/leaderboard/private
- https://adventofcode.com/2026/stats
- https://adventofcode.com/2025/about (prior year, for comparison)

Creator statements:

- Eric Wastl on throttle guidance, 2025-11-30: https://hachyderm.io/@ericwastl/115635807392934336 (mirroring https://www.reddit.com/r/adventofcode/comments/1pa472d/reminder_please_throttle_your_aoc_traffic/)
- User-Agent contact info request (linked as "requested by AoC creator" by tooling): https://www.reddit.com/r/adventofcode/comments/z9dhtd/please_include_your_contact_info_in_the_useragent/
- Google TechTalks, "Advent of Code: Behind the Scenes" (2021), transcript: https://exa.ai/library/podcast/s0c4p4xbdws/episode/n9f50lbrrdp

Tooling READMEs, docs, and source:

- advent-of-code-data README and source: https://github.com/wimglenn/advent-of-code-data, https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/models.py, https://github.com/wimglenn/advent-of-code-data/blob/main/aocd/utils.py
- aocd session cookie instructions: https://github.com/wimglenn/advent-of-code-wim/issues/1
- aocd rate limit request: https://github.com/wimglenn/advent-of-code-data/issues/59
- aoc-cli README and source: https://github.com/scarvalhojr/aoc-cli, https://github.com/scarvalhojr/aoc-cli/blob/main/aoc-client/src/lib.rs
- cargo-aoc docs: https://docs.rs/cargo-aoc (repo: https://github.com/gobanos/cargo-aoc; example template: https://github.com/gobanos/advent-of-code-2015)
- aocrunner README: https://github.com/caderek/aocrunner
- advent-of-code-client: https://www.npmjs.com/package/advent-of-code-client
- @jakzo/aoc: https://www.npmjs.com/package/@jakzo/aoc
- beakerandjake/advent-of-code-runner (token and .gitignore handling): https://github.com/beakerandjake/advent-of-code-runner/
- aocleaderboard (200 member cap): https://github.com/scarvalhojr/aocleaderboard/
- elf: https://pypi.org/project/elf/
- aoc_api docs (credential handling and errors): https://docs.rs/aoc_api/latest/aoc_api/session/struct.Session.html, https://docs.rs/aoc_api/latest/src/aoc_api/error.rs.html, https://docs.rs/advent-of-code-data/latest/advent_of_code_data/
- Community catalogue (archived): https://github.com/Bogdanp/awesome-advent-of-code

Community corroboration (secondary, labeled as such):

- https://www.resetera.com/threads/advent-of-code-2025-when-you-wish-upon-a.1368820/
- https://gathering.tweakers.net/forum/list_messages/2348714
- https://dev.to/alanwest/advent-of-code-2026-can-you-use-ai-the-faq-says-no-and-85-quit-by-day-10-3c05
