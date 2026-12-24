# printqueue

**Status on 23 December 2026 (before the 11:59 pm deadline): PARTIAL SUBMISSION — fieldwork not completed.**

The plan was a 20-job, hand-collected look at what actually happens at a college-gate Xerox counter: how long jobs really take by hour and type, whether the "5 minutes" promise holds, and which jobs earn the least per minute of machine time.

**Place (planned):** Shree Dhanlaxmi Stationery & Xerox, near the JSPM Wagholi gate, Wagholi, Pune — 2 minutes on foot from college.
**Person (planned):** the owner — name and date are left as placeholders because the visit never happened.
**Date:** not visited.
**Screen recording (3 min):** none — there is nothing real to record yet.

## What is done and what is not

Done:
- `research.md` — the problem, the person I planned to work with, two existing solutions that do not fit, and two sources I read.
- Secondary desk research (clearly not fieldwork): [desk_research.md](desk_research.md).
- `printqueue.py` — the tool: reads a jobs CSV and reports wait by hour and job type, promised-vs-actual, slow jobs, low earnings per minute, quietest hour, and a wait/price estimate for a new job.
- `add_job.py` — a small helper to type one job into `data.csv` at the counter.
- `observation_sheet.md` — the sheet and the data schema I was going to fill at the counter.
- `data.csv` — header only. **0 rows.**

Not done (the parts that need me at the counter):
- The 20 real jobs in `data.csv`.
- The two timestamped photos.
- The conversation with the owner.
- `fieldwork.md` — still the blank template with placeholders.
- `reflection.md` and the 3-minute screen recording.
- Exporting the AI chats — `ai-chats/` has only its README.

## Why it is not done

I could not do the counter visit: the Xerox / print shops around the college gate were shut for Christmas on the days I had left before the deadline. I did not want to fill `data.csv` with rows I did not observe, write a conversation that did not happen, or write a fieldwork report and reflection about a visit I never made. So `data.csv` is empty on purpose and the placeholders in this README and in `fieldwork.md` are left unfilled on purpose.

I emailed Vitra Jain before the deadline to explain this and to ask whether a short extension is possible once the shops reopen. The repo is public so the work that does exist can be checked.

## Why (the plan)

The rate card at Shree Dhanlaxmi Stationery & Xerox prices pages (₹2 B&W, ₹10 colour, ₹40–60 spiral binding). The owner's promise prices time ("5 minutes"). They are not the same thing: a 200-page bundle with binding blocks the copier while three 2-page jobs wait, and a 1-page lamination earns almost nothing for the minutes it holds the counter. `printqueue.py` is meant to turn 20 observed jobs into the two numbers the owner never writes down — real wait by hour and earnings per minute by job type.

Read `research.md` for the existing solutions that do not fit him.

## How to run

Python 3.9+, no third-party packages.

```bash
python printqueue.py                              # summary, wait by hour, wait by job type
python printqueue.py --hour 10                    # only jobs that arrived in the 10 o'clock hour
python printqueue.py --slow 15                    # jobs slower than 15 minutes
python printqueue.py --min-rate 5                 # jobs earning under ₹5 per minute
python printqueue.py --best-hour                  # quietest hour with 2+ jobs
python printqueue.py --estimate --pages 200 --copies 1 --type bw
```

`data.csv` is the input (schema in `observation_sheet.md`). Bad rows are skipped with a reason on stderr; a wait over 4 hours gets a warning instead of being dropped. `add_job.py` appends one row after checking it.

With the current empty `data.csv`, the tool reports:

```
No valid jobs in ...\data.csv for this filter. Add rows from observation_sheet.md.
```

For the same reason, `--estimate` also prints that message instead of an estimate right now.

## What it will get wrong (once real rows exist)

- **Wait includes the queue, not just the job.** A 10-page print that took 20 minutes at 10 am may have spent 15 of those minutes behind someone's 200-page bundle. The tool cannot separate service time from queue time with the fields it has.
- **Two windows, one day, one counter.** An hour with 2 jobs is an anecdote, not a pattern. Exam week and holidays look nothing like this.
- **Survivor bias.** Only jobs that were actually placed become rows. Students who saw the line and walked away never appear, so the real cost of the morning peak is understated.
- **Promised time is verbal.** "Come at 10:30" has to be converted to minutes by hand, which adds rounding to the owner's estimate.
- **Price is what was charged, not a rate card.** Discounts and rounding are recorded as charged, so per-minute earnings compare jobs, not fair prices.
- **A jam or toner change is invisible.** If the copier stopped for 5 minutes, it shows up as job time for whoever was at the counter.
- **It does not tell the owner what to charge.** That needs his cost per page (paper + toner + service), which was not measured.

## Files

| File | What it is |
|---|---|
| `research.md` | Problem, person, two existing solutions, two sources read |
| `fieldwork.md` | Blank template — the visit never happened |
| `observation_sheet.md` | The sheet to fill at the counter, plus the data schema |
| `data.csv` | Header only — 0 observed jobs |
| `printqueue.py` | The tool |
| `add_job.py` | Add one validated job row to `data.csv` |
| `ai-chats/` | README only — chats not exported |

## Data note

`data.csv` has no rows. Nothing was downloaded, scraped, generated or copied from a register, and no row was invented to fill the gap.

## Where AI helped

AI helped with the research summary, the CSV schema, the Python code and the README draft. The counter visit, the conversation, the 20 rows, the photos, the reflection and the recording were meant to be done by me, without AI — and none of them are done yet.
