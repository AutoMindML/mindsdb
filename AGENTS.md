# AGENTS Instructions

These rules apply to the whole repo.

## Ownership

- This repo owns the server, its handlers and its installation. A project that uses the server owns its engines, its data, its configuration file and the start of the process.
- An uploaded engine owns its model code. The `byom` handler only stores it, runs it and passes its options.

## Secrets

- Never read or print API keys, database passwords, session tokens, or the values in a server configuration file or a `.env` file.
- Keep them out of Git, command arguments, logs and error messages.
- Use synthetic values in tests and fixtures.

## Live operations

- Ask the user before a paid LLM request, a connection to a real database or an engine upload to a server in use. An uploaded engine runs its code with the rights of the server.
- Use a server with a temporary `MINDSDB_STORAGE_DIR` for your own checks. The default directory can hold the data of the user.

## Upstream

- Stay on MindsDB 25.12.0. Do not merge a newer upstream version, because upstream removed its machine learning handlers.
- Change the server code only for a concrete need. Each change makes the copy harder to compare with upstream.
- Keep `LICENSE`, `mindsdb/integrations/LICENSE` and all copyright notices unchanged. Keep the notice of the modification in `README.md`. The Elastic License 2.0 requires both.
- Do not run `ruff format` on the whole repo. The upstream files do not follow the formatter, so a full run hides the real changes.

## Handlers and dependencies

- Do not remove a handler only because no user calls it. The server code imports some handlers at startup, and its knowledge bases need others.
- List each handler that needs packages in `default_handlers.txt`. The lock file gets only the packages of the listed handlers.
- After a change to `default_handlers.txt` or a requirements file, write the lock file again with the command in its header. The setup installs only the lock file.
- Keep `setuptools` below 81. TPOT 0.12.2 imports `pkg_resources`, which later versions do not have.
- Start the server from the repo root while you develop. From another directory, Python imports the installed copy in `.venv`, which does not follow your changes.

## Git

- Write commits in [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/) format.
- Start the type, the scope and the description in lowercase. Keep the case of code identifiers and proper nouns.
- For a non-trivial change, write a commit body that explains why.
- Mark a breaking change with `!` and a `BREAKING CHANGE:` footer.
- Author commits as the user alone. Add no agent trailers or links, such as `Co-Authored-By` or a session URL.
- Commit as the plan progresses.
- Before you push, squash related commits into one commit to keep the history clean.
- Push only after the user approves that push. A push is public and starts pipelines.

## Tests

- Add a test to the repo only when it guards behavior that no existing test covers.
- The test must fail when that behavior breaks. Weigh this before you add each test. A test that cannot fail hides the break that it claims to guard.
- Run throwaway tests freely to check your work.
- Keep throwaway tests out of the repo unless they meet the bar above.
- Remove a test from `tests/known_failures.txt` when it passes again, which pytest reports as `xpassed`. Do not add a test that your change broke. The file lists the tests that failed before the first change to this copy, or that need network access.

## Validation

- Install the test packages in a new copy of the environment. They replace pinned packages, so an installation in `.venv` changes the server:
  - `rm -rf .venv-test && cp -r .venv .venv-test`
  - `VIRTUAL_ENV=.venv-test uv pip install -r requirements/requirements-test.txt`
- For each code change, run these three commands:
  - `uvx ruff@0.11.11 check mindsdb tests`
  - `.venv-test/bin/python -m pytest -n 4 --dist loadfile tests/unit/executor`
  - `.venv-test/bin/python -m pytest -n 4 --dist loadfile tests/unit --ignore=tests/unit/executor`
- Keep the two test commands separate. The tests share state, so one run of all unit tests reports false errors.
- After a change to the handlers, the packages or the setup, also run all README commands from a new clone.
- For a docs change, run each changed command and check each changed link.

## Docs

- Keep each doc concise and plain. Each sentence must carry information.
- Write only standing rules in `AGENTS.md`. A standing rule changes how an agent does later, unrelated tasks.
- Record a fact about one place or one failure at its source: a code comment, a test, a commit body, an ADR or an issue.
- Give the reason of a rule in the same list item, when an agent cannot derive it. The reason decides the cases that the rule does not name.
- Write English docs in US English, to the [ASD-STE100](https://www.asd-ste100.org/) writing rules:
  - Give one instruction in each sentence.
  - Write instructions in the imperative and in the active voice.
  - Use one word for one meaning, and one meaning for one word.
  - An instruction has 20 words or fewer. A description has 25 words or fewer.
- Review each sentence over these limits. Split it if it holds more than one instruction or fact.
- Use a numbered list for three or more instructions in a fixed order, also across sentences.
- Write a set of full-sentence items, or of more than five items, as a bullet list. Otherwise, the set can stay in one sentence, even when the sentence is over the limits.
- Write a non-English doc in two passes:
  1. Write an English draft to these rules.
  2. Translate the draft:
     1. Keep its sentence boundaries and one term for each concept.
     2. Keep commands, paths and code unchanged.
     3. Use the natural word order of the target language.
- Keep the wording of the upstream READMEs below the root. Correct only a statement that is false in this copy.
- Read `mindsdb/migrations/README.md` before you change a model of the storage database.
- Read `mindsdb/api/mysql/mysql_proxy/external_libs/README.md` before you copy code from another project.
- Read `mindsdb/integrations/handlers/<name>_handler/README.md` before you change a handler that has one.
