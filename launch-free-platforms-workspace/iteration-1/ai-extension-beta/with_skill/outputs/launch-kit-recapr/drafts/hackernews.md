# Hacker News: Show HN (optional): Recapr

**When:** Tue 26 Jan, 07:00–09:00 ET. Post the first comment straight away; Founder A stays online for 3–4 hours.
**Go / no-go:** post only if (a) someone can try it right away from the Chrome Web Store, and (b) if sign-in is required, you say so and link a 60-second demo video. Show HN rejects waitlists and landing pages. If you can't make trying it easy, skip HN; nothing else depends on it.
**URL field:** the Chrome Web Store listing or the landing page with a direct install button.
**Expect:** blunt questions about privacy (what's sent where), cost, "why not just use Gemini/ChatGPT", and accuracy. Answer plainly, admit limitations, and don't get defensive.
**Never** share the link asking for upvotes. Sharing it with "feedback welcome" is fine.
Re-read news.ycombinator.com/showhn.html before posting (rules last verified 2026-12 from general knowledge).

---

## title

```
Show HN: Recapr - Ask questions about a YouTube video, get timestamped answers
```

## first comment

```
Hi HN, I'm [Name]. My co-founder and I built Recapr, a Chrome extension that summarizes YouTube videos and lets you ask questions about the transcript.

The problem we hit: AI summaries of long talks are easy to produce and hard to trust. You get a confident paragraph and no way to check it without watching the video anyway.

So every answer Recapr gives cites the transcript segments it used, rendered as timestamps. Clicking one seeks the player to that point. The goal is that checking an answer takes five seconds.

How it works: the extension reads the caption track YouTube already provides for the video (no audio download or transcription on our side). We split the transcript into timestamped chunks, retrieve the relevant chunks for each question, and the model is instructed to answer only from those chunks and to cite their start times. If nothing relevant is retrieved, it says so rather than answering from general knowledge. [Adjust to match your actual pipeline and model provider.]

Limitations: it needs a caption track, so videos without auto-generated or uploaded captions don't work yet. Auto-captions with poor accuracy (heavy accents, technical jargon) produce worse answers. It's Chrome-only for now; Edge should work, Firefox doesn't yet.

Privacy: we only request access to youtube.com. Transcripts and your questions are sent to our backend and to [model provider] to generate answers; we [retention policy, e.g. don't store transcripts beyond 30 days / don't train on your data]. Details: [privacy policy link].

Pricing: free for [X] videos a day; $6/mo for unlimited. [If sign-in is required to try it, say so here and link a 60-second demo video for people who don't want to install.]

Chrome Web Store: [link]. I'd appreciate feedback, particularly on whether the citations are precise enough to be useful, and on failure cases you find.
```
