# Reddit: Recapr

**Before each post:** read the sub's sidebar and wiki: self-promo policy, required flair, promo-only days, minimum karma or account age, whether links are allowed. Post from a founder account with real comment history in that sub (start now).
**Spacing:** one sub per day, each post written separately (the spam filter catches near-duplicates). Stay 3–4 hours to reply.
**Never** ask for upvotes or use alt accounts. Reddit bans for vote manipulation.

Schedule: r/alphaandbetausers Tue 8 Dec · r/chrome_extensions Thu 21 Jan · r/SideProject Fri 22 Jan · r/GetStudying (or r/studytips) Thu 28 Jan.
Also good later, if rules allow: r/productivity (strict), r/ChatGPT (check self-promo rules), r/youtube (usually no promo, so skip unless allowed).

---

## title (r/alphaandbetausers, Dec 8)

```
Looking for beta testers: Chrome extension that summarizes YouTube videos and answers questions with timestamps
```

## body (r/alphaandbetausers, Dec 8)

```
Hi all. Two of us have been building Recapr, a Chrome extension that summarizes a YouTube video in a sidebar and lets you ask questions about it. Each answer links to the timestamp it came from, so you can jump to that moment and check it.

We have ~150 testers and want a few more who watch a lot of long videos (lectures, talks, podcasts, tutorials) before we open it up publicly in January.

What we'd ask of you:
- Use it on 5+ videos you'd actually watch
- Tell us where the summary or an answer was wrong or missing something
- 10-minute feedback form at the end (optional call if you're up for it)

What you get: Pro free for 3 months when it launches, and your feedback shapes what we build next.

Comment or DM and I'll send an invite. Happy to answer questions here.
```

## title (r/chrome_extensions, Jan 21)

```
I built a Chrome extension that answers questions about YouTube videos and links each answer to the timestamp
```

## body (r/chrome_extensions, Jan 21. Check sidebar rules/flair first. Replace the bracketed lesson with a real one or delete the bullet.)

```
My co-founder and I just made Recapr public after a few months of private beta with ~150 people.

What it does: on any YouTube video it opens a sidebar with a sectioned summary, and you can chat with the transcript. Every answer includes timestamps; click one and the player jumps there.

A few extension-specific things we learned, in case they're useful to anyone building here:
- We only request access to youtube.com. Asking for "all sites" early on scared off testers and slowed review.
- Injecting a sidebar into YouTube's layout breaks every few weeks when they ship UI changes. We now render into a shadow DOM container and have a check that runs on their page structure daily.
- Manifest V3 service workers going idle mid-request bit us on long videos. [one line on how you fixed it]

It's free for [X] videos a day; Pro is $6/mo if you need more.

Chrome Web Store: [link]

I'd really like feedback on the sidebar UX: does it get in the way of the video, and would you rather have it collapsed by default?
```

## title (r/SideProject, Jan 22)

```
I kept saving long YouTube talks for later and never watching them, so we built a way to ask them questions instead
```

## body (r/SideProject, Jan 22)

```
My "Watch later" list had 200+ videos, mostly 1-2 hour talks and podcasts. I'd skim AI summaries, but I could never tell if they were right, and I usually only wanted the answer to one question.

So my co-founder and I built Recapr, a Chrome extension. Open a YouTube video and you get a summary in a sidebar; ask it a question and the answer comes with clickable timestamps so you can jump to that moment and check it.

Where we are:
- 2 people, nights and weekends, about [N] months
- ~150 private beta users since [month], public this week
- Free tier plus a $6/mo Pro plan

Things we learned:
- Beta users cared far more about being able to verify answers (timestamps) than about summary quality. That changed our whole roadmap.
- Summaries are a commodity; nobody switches tools for a slightly better paragraph. The question-answering is what people came back for.
- [one honest mistake you made]

Link: https://recapr.app/?utm_source=reddit&utm_medium=sideproject

Would love brutal feedback, especially on pricing: is $6/mo reasonable for this, or would you expect it to be free?
```

## title (r/GetStudying (or r/studytips), Jan 28. Value-first; check self-promo rules - some ban tool links entirely)

```
How I get through 2-hour lecture recordings in about 20 minutes without missing the bits that matter
```

## body (r/GetStudying, Jan 28)

```
I watch a lot of recorded lectures and conference talks on YouTube. This is the routine that's worked for me:

1. Read the chapter list or transcript outline first (YouTube's "Show transcript" button, under the description). Write down 3 questions you expect the lecture to answer.
2. Skim at 1.5-2x until you hit a section that relates to one of your questions. Drop to 1x there.
3. After each section, pause and write a one-sentence summary from memory. If you can't, rewind 2 minutes.
4. At the end, answer your 3 questions without looking. Anything you can't answer is what you rewatch.
5. Turn the answers into flashcards the same day.

Step 1 and 4 are where most of the time savings come from: you stop watching passively and start hunting for answers.

Disclosure: I'm building a Chrome extension (Recapr) that automates steps 1 and 4: it summarizes the video and lets you ask questions, with timestamps to jump back to the moment. But the routine works fine with just the built-in transcript and a notebook. Happy to share the link if anyone wants it.

What do others do for long lecture videos?
```
