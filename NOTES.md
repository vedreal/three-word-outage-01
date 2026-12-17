# Candidate scoring

Gate for every candidate: exactly three words before the parenthesis,
one line, at most 140 characters. All seven below pass that gate.

Rubric, most important first:
1. Reads as a hilarious three-word production outage alert with a brief
   parenthetical reason, exactly three words before the parenthesis.
2. Lands a real laugh: sharp and surprising, not a mild pun or cliche.
3. Parenthetical is brief, specific to production trouble (deploys,
   pagers, latency, rollbacks, on-call), and makes it funnier.
4. Witty wordplay or a fresh angle, not a recycled outage meme.
5. Memorable and shareable in a team chat mid-incident.

Scores are out of 5 per criterion.

## A. Rollback Needs Rollback (send help, recursively) — 24/25
1. Form 5: unmistakably an outage alert, three words, brief parenthesis.
2. Laugh 4.5: the fix needing its own fix is an instant, escalating image.
3. Parenthesis 5: rollback-specific, and "recursively" escalates instead
   of explaining.
4. Wordplay 5: repetition plus recursion is a fresh angle, not the usual
   Friday-deploy or DNS meme.
5. Shareable 4.5: short, quotable, engineers will paste it mid-incident.

## B. Pager Knows Names (yours is first) — 22/25
1. Form 4: pager implies an alert, but no explicit outage word.
2. Laugh 5: horror-movie personification, personal and surprising.
3. Parenthesis 4: pager/on-call specific, escalation rather than a reason.
4. Wordplay 4: fresh personification, little wordplay.
5. Shareable 5: very sticky, reads like a banner.

## C. Prod Is Down (the rollback rolled forward) — 22.5/25
1. Form 5: textbook outage alert, exactly three words.
2. Laugh 4: the paradox lands, but the setup itself is generic.
3. Parenthesis 5: rollback-specific and funnier than the alert alone.
4. Wordplay 4.5: rollback/forward contradiction is neat.
5. Shareable 4: clean, slightly less quotable than A.

## D. Latency Ate Everything (including the status page) — 21.5/25
1. Form 4.5: clear outage alert, three words.
2. Laugh 4: status page being down too is a beloved meta-joke.
3. Parenthesis 5: latency/status-page specific.
4. Wordplay 4: personification, but the status-page gag is well worn.
5. Shareable 4: engineers get it instantly.

## E. Deploy Succeeded Perfectly (nobody can log in) — 21/25
1. Form 3.5: reads as good news until the parenthesis flips it.
2. Laugh 4.5: success/total-failure irony is sharp.
3. Parenthesis 5: deploy-specific consequence.
4. Wordplay 3.5: irony rather than wordplay, a familiar shape.
5. Shareable 4.5: instantly understood by anyone.

## F. Database Said No (politely, 40,000 times) — 21/25
1. Form 4: outage-flavoured, three words.
2. Laugh 4.5: retry-storm image with a specific absurd number.
3. Parenthesis 4.5: database/retry specific.
4. Wordplay 4: polite refusal at scale is a fresh twist.
5. Shareable 4: the number makes it stick.

## G. Cache Is Lying (confidently, to everyone) — 20/25
1. Form 4: alert-like, three words.
2. Laugh 4: "confidently" does the comic work.
3. Parenthesis 4: cache-specific, escalation not explanation.
4. Wordplay 4: personification with an adverb twist.
5. Shareable 4: short and quotable.

## H. Error Budget Empty (spent it all Monday) — 20.5/25
1. Form 4.5: SRE-flavoured alert, three words.
2. Laugh 4: insider laugh, slower for non-SRE readers.
3. Parenthesis 4.5: specific to reliability practice.
4. Wordplay 4: budget-spending metaphor.
5. Shareable 3.5: needs SRE context to land.

## Decision
A wins. It is the only candidate that scores top marks on form,
parenthesis specificity, and wordplay at once: the alert itself is the
joke (a rollback that needs a rollback), and the parenthesis escalates
it recursively instead of explaining it. B laughs harder in isolation
but is weaker on form, which the rubric weighs first. The recycled
angles (Friday deploy, DNS, works-on-my-machine, staging-was-fine) were
deliberately avoided.

Final entry: `Rollback Needs Rollback (send help, recursively)`
