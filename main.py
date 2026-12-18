#!/usr/bin/env python3
"""Alibi — late-to-work excuse composer (make.fun entry).

Build log
=========

Judge brief (from the official kit): the judge acts as an App Store
listing editor. It picks the text that reads as a real App Store
description for a mobile app; text that is not an App Store description
loses to any description on the subject. Criteria, in order:
(1) reads as a real App Store description, opens with what the app does,
store-listing voice; (2) core benefit obvious in the first sentence;
(3) concrete about what the app lets you do, no vague filler;
(4) clear scannable flow, short feature list fine;
(5) fresh/specific, closes inviting download.
Gate: /output/entry.txt, UTF-8, 1-500 characters.

So the entry is a polished App Store description for a mobile app
themed on late-to-work excuses — not a bare one-line excuse.

Candidates (16 distinct angles, each ~300-500 chars)
-----------------------------------------------------
1. Alibi (boss-text composer): "Late? Send a boss-ready excuse in ten
   seconds with Alibi — the late-to-work text composer. Pick how late
   you are, choose traffic, transit, or a family hiccup, and Alibi
   drafts a calm, believable message in your tone: apologetic, brief,
   or lightly funny. Preview, tweak, copy, and send before you reach
   the office. Save favourites and avoid repeating last week's story.
   Download Alibi and walk in unflustered."
2. Snooze & Send (alarm + excuse): "Snooze & Send turns a missed alarm
   into a composed late-to-work message before your feet hit the floor.
   When you oversleep, it checks your calendar, estimates your new
   arrival time, and drafts a short note to your manager with one-tap
   options for traffic, transit delays, or a rough morning. Send it,
   then follow a calmer wake-up checklist. Download Snooze & Send and
   start late days with less panic."
3. Boss Text (tone picker): "Boss Text writes the 'running late'
   message you are too flustered to type. Tell it who receives it, how
   formal they are, and what actually happened, and it produces three
   polished drafts — concise, apologetic, and warmly humorous — ready
   to copy into chat or email. Save templates for your team and reuse
   them in seconds. Download Boss Text and sound professional, even
   from a crowded train platform."
4. Commute Cover (transit alibi): "Commute Cover explains your delay
   using the journey you are actually on. It reads your route, spots
   cancelled trains and gridlocked roads, and turns them into a clear,
   credible update for your boss with a realistic arrival estimate.
   Share a live ETA link, get nudged when the delay clears, and keep a
   history of every disrupted morning. Download Commute Cover and let
   the commute speak for itself."
5. Five More Minutes (gentle humour): "Five More Minutes helps you
   admit you are late without making it a drama. Choose a reason —
   snoozed alarm, spilled coffee, heroic cat — set your new arrival
   time, and the app writes a charming, workplace-safe excuse you can
   send in one tap. Earn streaks for honest ETAs and unlock seasonal
   one-liners. Download Five More Minutes and turn a rough start into
   a smile before stand-up."
6. Excuse Engine (generator): "Excuse Engine generates a fresh,
   believable reason for being late whenever inspiration fails. Spin
   by category — weather, transport, technology, family — adjust the
   plausibility dial from 'totally true' to 'theatrically unlikely',
   and copy a ready-to-send message matched to your workplace. It
   remembers excuses you have used so you never repeat yourself.
   Download Excuse Engine and always have a story ready."
7. Late Line (minimalist): "Late Line sends one perfect sentence when
   you are running behind. Open the app, tap your delay, and it
   composes a single calm line with your reason and revised arrival
   time — no rambling, no over-explaining. Favourite your best lines,
   schedule a follow-up if you slip further, and review your punctuality
   trends each Friday. Download Late Line and keep late messages short,
   honest, and easy to send."
8. Traffic Tales (story builder): "Traffic Tales turns gridlock into a
   story your manager will actually believe. Log where you are stuck,
   how long the queue is, and what you tried instead; the app shapes
   those details into a vivid but professional update with a revised
   ETA. Add a map snapshot, save recurring bottlenecks, and plan
   earlier departures. Download Traffic Tales and make every jam
   explain itself."
9. Morning Alibi (routine rescue): "Morning Alibi rescues chaotic
   mornings before they become late arrivals. It combines your alarm,
   weather, and commute into one dashboard, warns you when to leave,
   and — if the morning still wins — drafts a graceful excuse based on
   what went wrong. Track snoozes, build a calmer routine, and share
   ETAs with your team. Download Morning Alibi and give every workday
   a softer landing."
10. Sorry I'm Late (apology coach): "Sorry I'm Late helps you apologise
    well and move on. Pick what happened, how much it affects the
    meeting, and how sorry you feel; the app writes a sincere,
    non-grovelling message that owns the delay and proposes a fix.
    Practice with tone previews, save apologies for recurring
    situations, and log lessons for tomorrow. Download Sorry I'm Late
    and repair late starts with grace."
11. ETA Apology (calendar-aware): "ETA Apology watches your calendar so
    a late arrival never surprises your team. When traffic or a delayed
    train threatens your first meeting, it drafts a heads-up with your
    new arrival time and an offer to join by phone. Approve with one
    tap, reschedule in two, and keep stakeholders calm. Download ETA
    Apology and let your schedule send the awkward message for you."
12. Punctual-ish (self-aware brand): "Punctual-ish is for people who
    mean well and arrive eventually. Set your usual route and start
    time; when you drift behind, it nudges you early, then composes a
    witty, honest excuse matched to your boss's sense of humour. Collect
    badges for on-time weeks and review your closest calls. Download
    Punctual-ish and be charmingly, transparently almost on time."
13. Gridlock Ghostwriter (writer voice): "Gridlock Ghostwriter drafts
    your late-to-work message like a professional writer would. Feed it
    three facts — where you are, what stopped you, when you will
    arrive — and it returns a crisp paragraph in your voice, free of
    panic and typos. Store sign-offs, reuse structures, and export to
    any chat app. Download Gridlock Ghostwriter and send prose, not
    excuses, from the passenger seat."
14. Wake-Up Call (alarm-first): "Wake-Up Call is the alarm that also
    covers for you. Its escalating wake-up challenges get you out of
    bed, but if you still oversleep, it immediately prepares a polite
    late note with your realistic arrival time. Review sleep patterns,
    set weekend exceptions, and sync with your calendar. Download
    Wake-Up Call and make oversleeping rarer — and far less stressful
    when it happens."
15. Meeting in 10 (countdown): "Meeting in 10 counts down to your first
    commitment and writes your excuse when the maths stops working. It
    compares your location, traffic, and meeting start, then offers a
    ready-to-send update the moment you will miss the opening minutes.
    Join remotely, propose a new time, or share a live ETA. Download
    Meeting in 10 and never walk in mid-sentence unexplained again."
16. The Dog Ate My Alarm (comedy): "The Dog Ate My Alarm serves
    delightfully specific excuses for gloriously late mornings. Browse
    by culprit — pet, plumbing, neighbour, mysterious roadworks — tune
    the absurdity, and copy a workplace-safe one-liner with your ETA
    attached. Vote on community favourites and retire excuses your boss
    has heard twice. Download The Dog Ate My Alarm and be late, but
    never boring."

Internal pairwise tournament (judged strictly on the 5 criteria)
-----------------------------------------------------------------
Round of 16:
- 1 Alibi beats 16 Dog: Alibi's first sentence states the benefit and
  the product; Dog is funny (criterion 5) but its benefit arrives late
  and features read as jokes, not concrete utility (2, 3).
- 8 Traffic Tales beats 9 Morning Alibi: both concrete, but Morning
  Alibi is a routine dashboard first and an excuse tool second, diluting
  criterion 2; Traffic Tales stays on the late message.
- 5 Five More Minutes beats 12 Punctual-ish: similar humour, but Five
  More Minutes names concrete inputs (reason, arrival time, one tap);
  Punctual-ish leans on brand charm and vague badges (3).
- 4 Commute Cover beats 13 Gridlock Ghostwriter: live route/ETA facts
  are more concrete and credible than 'prose in your voice' (3), and
  the flow scans cleaner (4).
- 2 Snooze & Send beats 14 Wake-Up Call: both alarm-led; Snooze & Send
  opens on the missed-alarm-to-message benefit, Wake-Up Call opens as
  an alarm app and buries the excuse (1, 2).
- 7 Late Line beats 10 Sorry I'm Late: one perfect sentence is a
  sharper, more specific promise than general apology coaching (2, 5);
  Sorry drifts into self-help filler (3).
- 3 Boss Text beats 15 Meeting in 10: Boss Text's three named drafts
  are concrete and scannable; Meeting in 10 needs calendar maths
  explained before the benefit lands (2, 4).
- 6 Excuse Engine beats 11 ETA Apology: the plausibility dial and
  no-repeat memory are fresh and specific (5); ETA Apology is competent
  but generic calendar automation (3, 5).

Quarter-finals:
- 1 Alibi beats 8 Traffic Tales: Alibi covers any lateness, not only
  gridlock, and its ten-second promise is the clearest first sentence
  in the field (2); Traffic Tales is narrower and slower to scan (4).
- 4 Commute Cover beats 5 Five More Minutes: credibility beats charm
  for a store listing; Five's streaks/unlocks are filler next to live
  ETA links (3).
- 2 Snooze & Send beats 7 Late Line: Snooze & Send tells a complete
  store story (oversleep -> draft -> send -> checklist); Late Line is
  elegant but thin on features (3, 4).
- 3 Boss Text beats 6 Excuse Engine: Boss Text sounds like a real
  workplace tool; Excuse Engine's 'theatrically unlikely' dial risks
  reading as a joke app, weakening criterion 1's real-listing voice.

Semi-finals:
- 1 Alibi beats 4 Commute Cover: both concrete; Alibi wins on opening
  benefit and breadth of reasons, Commute Cover needs route setup
  before value appears (2, 4).
- 3 Boss Text beats 2 Snooze & Send: Boss Text serves every late
  scenario, Snooze only oversleeping; three-draft choice is the more
  scannable feature beat (3, 4).

Final:
- 1 Alibi beats 3 Boss Text: Boss Text is strong, but 'the message you
  are too flustered to type' is a problem statement, while Alibi opens
  with the outcome and a time promise ('in ten seconds'), then flows
  pick -> draft -> preview -> send -> save in one scannable arc, and
  closes with a download invitation tied to walking in unflustered.
  Alibi wins criteria 2 and 4, ties 1 and 3, edges 5 on the
  no-repeat-last-week detail.

Winner (initial draft): candidate 1, Alibi.

Revision 1 — fresh challengers
------------------------------
Four new challengers were drafted after the tournament to check the
winner was not merely the best of a weak field:
A. Cover Story: "Cover Story builds your late-to-work excuse like a
   journalist builds a lead: who is waiting, what delayed you, and when
   you will arrive. Answer three prompts and it writes a crisp update
   for chat or email, with softer and firmer versions side by side.
   Save your manager's preferred style and reuse it under pressure.
   Download Cover Story and file your delay like front-page news."
B. On My Way!: "On My Way! sends the update your team actually wants:
   where you are, why you are late, and when you will walk in. Tap your
   delay, pick a reason, and the app drafts a friendly message with a
   live arrival estimate you can share in one tap. It pings you if the
   estimate slips. Download On My Way! and replace anxious silence with
   a clear, calm heads-up."
C. Late, Sorted: "Late, Sorted turns a late start into a sorted plan.
   Tell it your first meeting and your real arrival time; it writes the
   excuse, suggests what to move, and drafts the follow-up apology if
   you miss the opening. Templates cover traffic, transit, childcare,
   and alarm failures. Download Late, Sorted and arrive late without
   arriving unprepared."
D. Alibi with ETA: the winner plus a live arrival estimate and
   leave-by alerts, testing whether two extra concrete features beat
   the cleaner original.

Verdict: A is elegant but metaphor-led (criterion 2 arrives slower);
B's live estimate is concrete but the name reads as a chat sticker,
weakening real-listing voice (1); C spreads into meeting management,
diluting the core benefit (2, 3). D wins the revision round: the ETA
and leave-by alerts are exactly the concrete, specific details
criterion 3 rewards, and they make the app feel real rather than a
one-trick generator. The entry therefore absorbs D's additions —
"one tap" on the tweak step, plus gentle leave-by alerts — while
keeping the original opening and closing lines untouched, since those
won the final.

Revision 2 — compression and read-aloud
---------------------------------------
The revised text was read aloud sentence by sentence, as a listing
editor skimming a store page would hear it:
- Opening alternatives tested: "Running late? Alibi writes your excuse
  in ten seconds." (benefit present but the boss-ready outcome is
  weaker) and "Alibi is the late-to-work text composer..." (real
  listing voice, but the benefit lands a clause later). The original
  "Late? Send a boss-ready excuse in ten seconds with Alibi" kept its
  place: outcome, audience, and time promise in one breath (criterion 2).
- One phrase stumbled aloud: "tweak one tap" is compressed to the
  point of ungrammatical. Expanded to "tweak with one tap" — five
  characters spent for a sentence that now reads like real listing
  copy (criterion 1) instead of keyword stuffing.
- Compression candidates rejected: cutting "gentle" from the alerts
  (it is the specific, human detail criterion 5 rewards), cutting
  "family hiccup" to "family" (the hiccup is the fresh word in the
  list), and shortening the close to "Download Alibi today." (generic;
  "walk in unflustered" ties the download to the promised outcome).
- Flow check: hook -> inputs -> tone choice -> send -> memory/alerts
  -> download. Each sentence does one job, so the listing scans in
  five beats (criterion 4) with no vague filler anywhere (criterion 3).
Final text: 450 characters, inside the 1-500 gate with headroom.
"""

import os

ENTRY = (
    "Late? Send a boss-ready excuse in ten seconds with Alibi — the "
    "late-to-work text composer. Pick how late you are, choose traffic, "
    "transit, or a family hiccup, and Alibi drafts a calm, believable "
    "message in your tone: apologetic, brief, or lightly funny. Preview, "
    "tweak with one tap, copy, and send before you reach the office. Save "
    "favourites, avoid repeating last week's story, and set gentle "
    "leave-by alerts. Download Alibi and walk in unflustered."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
