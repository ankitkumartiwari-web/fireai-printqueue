# Observation sheet — 20 jobs at the counter

Fill this by hand while standing at the counter, then type it into `data.csv` the same evening. One row = one customer's job, from the moment they reach the counter to the moment they leave with the prints.

## Before you start

- Ask the owner for permission and tell him you are not writing down names or phone numbers.
- Stand to the side, out of the queue. Do not hold up the counter.
- Start the stopwatch when the customer reaches the counter; stop it when the printed job is handed over and paid for.
- Write "promised" as the words he actually used: "5 minutes", "10 minutes", "come at 10:30" (convert to minutes from arrival).
- Include small jobs. If you only record big jobs, the per-minute numbers will lie.
- Record every job in the window until you have 20; do not cherry-pick the interesting ones.
- If a job's price is not visible to you, write the row in the notes and leave `price` blank — the tool will skip it with a reason rather than take a guess.

## Columns

| Column | What to write | Example |
|---|---|---|
| `date` | YYYY-MM-DD | 2026-12-22 |
| `time_in` | HH:MM when the customer reached the counter | 09:42 |
| `time_done` | HH:MM when the job was handed over | 09:49 |
| `job_type` | bw / colour / binding / lamination / scan / photo / mixed | bw |
| `pages` | Pages in the document (one side each) | 30 |
| `copies` | Number of copies | 1 |
| `colour` | y or n | n |
| `binding` | y or n (spiral/soft binding in this job) | n |
| `promised_min` | Minutes he promised, as a number (blank if none) | 5 |
| `price` | Rupees charged, total for the job | 60 |
| `notes` | What the job actually was, any discount, anything odd | "notes xerox, double side" |

The tool computes `wait` (time_done − time_in) and `rate` (price ÷ wait). It flags rows where `time_done` is before `time_in` or the wait is over 4 hours, because those are usually a typo or a forgotten ticket.

## The 20 rows

| # | date | time_in | time_done | job_type | pages | copies | colour | binding | promised | price | notes |
|---|------|---------|-----------|----------|-------|--------|--------|---------|----------|-------|-------|
| 1 |  |  |  |  |  |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |  |  |  |  |  |
| 4 |  |  |  |  |  |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |  |  |  |  |  |
| 6 |  |  |  |  |  |  |  |  |  |  |  |
| 7 |  |  |  |  |  |  |  |  |  |  |  |
| 8 |  |  |  |  |  |  |  |  |  |  |  |
| 9 |  |  |  |  |  |  |  |  |  |  |  |
| 10 |  |  |  |  |  |  |  |  |  |  |  |
| 11 |  |  |  |  |  |  |  |  |  |  |  |
| 12 |  |  |  |  |  |  |  |  |  |  |  |
| 13 |  |  |  |  |  |  |  |  |  |  |  |
| 14 |  |  |  |  |  |  |  |  |  |  |  |
| 15 |  |  |  |  |  |  |  |  |  |  |  |
| 16 |  |  |  |  |  |  |  |  |  |  |  |
| 17 |  |  |  |  |  |  |  |  |  |  |  |
| 18 |  |  |  |  |  |  |  |  |  |  |  |
| 19 |  |  |  |  |  |  |  |  |  |  |  |
| 20 |  |  |  |  |  |  |  |  |  |  |  |

## Questions for the owner (20 minutes)

1. What do you tell a customer when you say "5 minutes" — is that the copier time or the time in the queue?
2. Which jobs take longer than you expect? (notes bundles, colour, binding, cutting, scanning)
3. Which hour is the worst? What do students say when they see the line?
4. Do students leave without ordering if the queue is long? Does that happen more in the morning or evening?
5. How do you decide the price for binding and lamination — per piece, by thickness, by habit?
6. Do you charge less for big orders (100+ pages)? How much?
7. Has a customer ever complained that the job took longer than promised? What did you do?
8. When the copier jams or runs out of toner, how many minutes are lost, and who do you tell?

Ask for numbers, not opinions. Write the three things he said in his own words, not mine.
