# The problem, in five lines

1. The Xerox shop outside my college gate tells every customer "5 minutes", but at 9:45 am and 4 pm the counter has four people in line and the real wait is 15–30 minutes, so students miss the start of class.
2. The owner quotes wait by feel. He has no record of which jobs actually take long (a 200-page notes bundle, spiral binding, colour prints) or which ones pay less than the machine time they eat.
3. He charges per page (₹2 for B&W, ₹10 for colour) and ₹40–60 per spiral binding, so a 2-page job and a 200-page job look like the same business per page — but one earns ₹5 a minute and the other ₹12.
4. Students cannot tell whether to wait, come back, or walk to the next shop, and the owner cannot tell which hour is costing him customers.
5. I want a 20-job record from one counter that answers: what is the real wait by hour and job type, and which jobs are underpriced per minute?

# My person

**The owner (name withheld at his request)**, owner at **Shree Dhanlaxmi Stationery & Xerox** (walking distance from my college, 2 minutes on foot).
He is at the counter all day, sets the prices and makes the "5 minutes" promise himself, and currently keeps no written record of how long jobs take or what he promised.

# Two existing solutions, and why they do not fit him

**1. Queue-management apps (Qminder, Waitwhile and similar).**
They give customers a digital ticket, a check-in kiosk, SMS updates, a waiting-room TV and analytics. They are subscription products built for clinics, banks and service offices, and they assume customers check in on a device. A two-person print counter with 15–30 walk-ins a day, cash/UPI and no receptionist will not add a kiosk or pay a monthly fee — and none of these tools tell the owner anything about pricing per job.

**2. The owner's own "come back in 10 minutes" + a per-page rate card.**
This costs nothing and is what he does today. But it leaves no record: promised time is never compared with actual time, the busiest hour is invisible, and a per-page rate treats a 2-page print and a 200-page bound report as the same work per page. Add-ons like binding and lamination are priced by habit, not by the minutes they take.

# Sources I actually read

**1. MSMETOOLS — "Xerox and Printing Shop Business in India (2026)"**
https://msmetools.com/in/business/services/printing-shop-business — read 22 Dec 2026.
- A B&W A4 copy costs roughly 45–55 paise in paper and toner and sells for ₹1–₹3; college-area shops sit at the lower end of the price table.
- The worked campus-shop example breaks even around ₹4,750 of sales a day, so machine minutes and uptime decide profit.
- Spiral binding (₹30–₹80), lamination and colour are the margin add-ons — but the article prices everything per page/piece, never per minute of counter or machine time, which is the gap I want to measure.

**2. Qminder — Queue Management System features**
https://www.qminder.com/features/ — read 22 Dec 2026.
- The system is a check-in kiosk or remote QR sign-in, SMS updates, a waiting-room TV, staff dashboard and analytics, sold as a subscription.
- It is designed for hospitals, banks, government offices and campus admission desks — places with a receptionist and a formal queue.
- For a print counter the customer-side hardware and monthly cost are overkill, and the analytics cover wait time and staff performance, not whether a job is priced right for the minutes it takes.

# What I will build

`printqueue.py` reads `data.csv` — 20 jobs to be watched at Shree Dhanlaxmi Stationery & Xerox's counter, recording arrival, finish, pages, copies, type, what was promised, what was charged — and prints median wait by hour and job type, promised-vs-actual, the quietest hour, and the jobs earning least per minute. No app, no API, no generated rows.

**Status (23 Dec 2026):** the tool is written, but the 20 jobs were not collected — the Xerox / print shops near the gate were shut for Christmas before the deadline, so `data.csv` is empty. See `README.md`.
