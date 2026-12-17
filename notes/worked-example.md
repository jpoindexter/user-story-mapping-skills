# Worked example

A hypothetical food-rescue group coordinates grocery pickups with volunteers. Its coordinator assigns pickups through group messages, then manually checks whether anyone arrived and whether the food reached a pantry. The people and measurements below are synthetic.

## Frame the change and map today

The requesting customer is the pantry operations lead. The principal users are the pickup coordinator and volunteers. Grocery staff hand over packages and the pantry receiver confirms receipt.

A coordinator shared a pickup in a group chat at 16:00. Two people volunteered within a minute. Each thought the other had been assigned. At 17:20 the coordinator noticed that nobody was on the way and covered it personally.

The intended outcome is **more pickups claimed by exactly one volunteer in time to complete handoff**. A shared board is a possible output. The organizational impact to test later is fewer missed pickups and less coordinator time spent following up.

| Actor | Step | Example |
| --- | --- | --- |
| Coordinator | Announce pickup | Share time, branch, and contact method |
| Volunteer | Decide whether to take it | Check availability and pickup window |
| Coordinator | Confirm the owner | Resolve duplicate offers or lack of a reply |
| Volunteer | Collect and deliver | Pick up at the grocery branch and hand over |
| Pantry receiver | Confirm receipt | Record time and notify coordinator |

The duplicate-offer example is one anecdote. Observe more cases before claiming that it is prevalent. Find out what happens when someone drops out or cannot contact the store.

## Draw the first release slice

Frame the first group as one pantry, two grocery branches, and an existing set of trained volunteers. Map activities left to right with options underneath each one.

| Release lane | Publish | Decide | Claim | Handoff and receipt |
| --- | --- | --- | --- | --- |
| First useful release | Coordinator enters branch and time | Volunteer reads a short available-pickup list | First valid claim wins; next volunteer sees assigned status | Existing phone and in-person handoffs plus one receipt confirmation |
| Later options | Store self-service | Distance filters and reminders | Waitlist and self-serve reassignment | Photo log and reporting |

Retell the first lane from the coordinator’s initial request to pantry confirmation. Give the coordinator an explicit fallback for a volunteer who withdraws. Later audience and cases stay below the line. If pantry staff cannot see received items, there is a gap in the first lane even if claiming works.

## Separate learning from delivery

To learn whether timing and owner status actually reduce phone calls, use a small manual trial with representative volunteers and the two branches. Share the next two pickup windows in a simplified list and record what volunteers do when one is already claimed. Define a useful signal up front, such as a reduction in duplicate offers and fewer ownership questions, with no missed pickup due to the trial. A manual trial answers a narrower question than production traffic.

For the internal opening slice, connect one coordinator listing to a volunteer claim and a visible result. Exercise the contention rule in a test environment. The middle slice includes receipt and coordination fallback. The endgame covers accessible status indicators and other remaining release checks. These internal checkpoints need only enough behavior to inspect their purpose.

## Refine one story and confirm it

**Card:** Claim an open pickup.

**Conversation:** What will each volunteer see if two people try at the same time? What happens when the pickup window has passed? Who can reopen an assignment?

**Confirmation examples:**

- Given one open pickup and eligible volunteers A and B, when both submit a claim, one claim succeeds and the other user sees that it was assigned.
- Given an assignment after its claim deadline, attempting to claim displays the time constraint and leaves ownership unchanged.
- Given a marked cancellation, an authorized coordinator can publish a replacement while retaining the outcome for the original assignment.

A follow-up notification, fully self-serve reassignment, and a waitlist are distinct options. Keep the screen simple enough for the first audience before choosing any of them.

## Review and learn

The team exercises the new result, checks the plan against the map, and chooses one process improvement. In a separate review, volunteers perform the claiming task in a realistic scenario without receiving a feature demo first. The operations lead sees enough of the built path to assess whether it fits pantry responsibilities.

Near the release date, grade each activity against the outcome. Suppose publishing, deciding, and claiming meet expectations, but receipt confirmation is unreliable. Address that activity, narrow the rollout to a coherent path with an explicit manual fallback, or hold the release.

After rollout, compare claim time, ownership ambiguity, missed pickups, and coordinator follow-up with the baseline for the same branches. Ask volunteers and coordinators what they did differently. Put recurring needs and mismatches back on the map before writing the next slice.
