# Principle: Prove It Works

Never claim work is done, fixed, or passing based on memory, intuition, or "it should work." Run the real check **after your last edit** and inspect its actual output.

## Rules

- **Code changes:** run the relevant test suite, linter, and build command; cite the exact command and pass/fail result.
- **Bug fixes:** reproduce the failure first (or write a failing test), apply the fix, then confirm the failure disappears.
- **Visual / diagram changes:** render locally in light and dark mode and inspect the actual output before committing.
- **Unverified gaps:** if something cannot be checked locally (a live service, mobile gesture, hosted renderer), list it explicitly under **Not verified** — never hide it.
