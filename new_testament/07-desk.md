# 07. A Desk where yesterday's result can never impersonate today's work

## A concrete identity trap

The folder in the public repository is `sample-meeting`. The object's internal event ID is `tuned-meeting`. Those strings are not interchangeable. A Desk importing the file should create its own local identifier and retain the original identity as provenance. A phone asking what is active should be told about the selected local event. Never let an imported title or internal ID choose a directory. Do not rewrite the reference sheet to conceal the example.

Separate three questions: Which event is on screen? Which generation of its inputs produced this result? Which generation is in use by Live? For example, a user can read the Thursday results, duplicate the event to prepare Friday, and go live with Thursday. Editing Friday changes neither Thursday's display nor its phone packet. Starting a new simulation on Thursday during a real conversation must not replace the active snapshot halfway through a sentence.

## Draft to generation

Use a local event identifier plus an immutable generation fingerprint. A reference fingerprint in `bench.job_key` hashes canonical JSON: input file contents in a defined order, tone data, prompt versions, nonsecret inference settings, and model identities. Include the actual source names and text rather than modification times. Do not use Python's process-randomized `hash()` for durable seeds. For a repeatable seed take the first four bytes of a content digest over event generation, step and attempt; if the provider has a smaller range, reduce it explicitly. Never include a key, token or contact address from configuration in a fingerprint input. A fingerprint is not permission to publish private work.

Suggested on-disk design for review before modifying the current Engine: keep the current input and work paths for the running generation. Write a tiny manifest next to status with generation, byte hashes for completed outputs, and the last fully accepted turn. Before Continue, compare the manifest with a fresh input fingerprint under the same writer lock. If unequal, offer an explicit fresh generation rather than resuming the wrong run. `bench.desk_state` demonstrates the display decision. A different completed hash yields Draft, not Ready. A running mismatch is a conflict, not a reason to show Continue.

For a clean import, parse and validate before making it visible. Check schema, four unique tone keys, all per-moment lines, legal best tone, no hidden sheet fields, no duplicate IDs and consistent reading material. A syntactically valid object with an empty moment array cannot support instant mode. Preserve the selected active event when a new import fails. An imported Ready event might contain no work directory. Determine Ready from validated completed data before treating the absence of work as Draft. If it has no original inputs, disable “simulate again” until the user supplies them. Never invent a goal from the forecast.

## Commit protocol for files

One writer owns the event status. For an update, serialize to an exclusively created temporary sibling, flush and sync the file, then atomically replace the target on the same filesystem. For power-loss resilience on platforms that support it, sync the directory as well. Record a completed status only after the artifact is visible and validates. A reader may see the old complete version or the new complete version, never half of each. A result for a stale generation can be filed as a failed attempt but cannot activate itself.

Exercise these failure cuts on a synthetic event copy:

1. Crash after writing half a temporary file. Reopen. The old target remains readable; no completion marker points at the temporary file.
2. Crash after replacing the run file but before updating progress. Reconcile the saved turns first. If the next turn already exists and its predecessor matches, advance the checkpoint without appending another copy.
3. Crash after reserving a paid attempt but before receiving its answer. The charge is unknown. Keep the reservation against the cap. A network retry is a new attempt even when it does not consume a semantic rejection retry.
4. Restart the Desk while the child remains alive. A process number alone can be reused. Verify the generation-specific ownership record or hand back control only after an explicit liveness check. Never signal a different process because it inherited the number.
5. Stop while parallel runs are working. Close admission to new calls immediately. Collect or abandon outstanding results according to their generation. Do not let two workers clear the stop flag independently. The owner clears it after draining.

## Price guard before parallelism

The project has two bills. The cost of this OpenCode conversation is not on the Engine's counter. The Engine can count its own requests; the operator controls the OpenCode context. Neither can claim an exact reduction without the actual invoices. Keep prices out of prose defaults. Label rate source and time. Ask for an explicit ceiling in the billing currency before a new paid experiment. If current rate or maximum billable work is unknown, state that, use a local fixture, and stop before submission.

`bench.Allowance` models a reservation under a lock. In the test there are 1,000 imaginary billing units and 100 available calls. Thirty workers try to reserve 300 units apiece. Only three may enter. A response that costs 100 releases 200, admitting one more. Settling the same ticket twice is an error. An over-ceiling charge stops admission. This proves the in-process arithmetic, not crash durability or a provider guarantee. In production write the ticket and bound to the durable ledger before releasing the writer lock, and reload all unsettled tickets on restart. Never refund a cancelled HTTP call just because a screen stopped waiting for it.

Build a conservative quote per role from a verified upper input-token count, maximum output including reasoning, and any fixed charges. For rates in dollars per million tokens, the numeric rate times token count is in millionths of a dollar; use decimal arithmetic and round upward to a whole unit per charge. Treat cache discounts as zero until confirmed. If routing can change prices, bind the quote to the permitted providers or refuse to offer a hard currency guarantee. Limits for calls, tokens and currency all apply; crossing any one closes admission. Count transport attempts separately from successful model replies. A 429 may leave the JSON repair counter untouched but still needs a bounded wait and a stop check.

## Disclosure that follows the actual route

Use fully resolved per-role destinations. `bench.destinations` extracts distinct nonloopback hosts, including a second provider used only for the Coach. Test a loopback server, a LAN host, mixed roles and a remote fallback. A LAN host is another computer even if the address is private. A local proxy may still forward externally. Endpoint inspection alone cannot prove no data leaves a machine. For a claim of offline operation check the actual preset, fallback policy and a disconnected test.

Show the simulation destination above Start and the Live destination before the session. During cloud development text can leave the laptop even though raw audio stays local. A user who reads only the microphone notice must not be left with the impression that a cloud writer is an offline writer. The local Wire transport needing no internet and the entire system needing no internet are different claims.

## What a beginner should see

The most useful progress sentence names an object that can be recovered: “Round 2, meeting 3: saved turn 11. Waiting for the next speaker.” A stop receipt says “Saved through turn 11. Continue starts at turn 12.” If the last attempt is uncertain, add “One request may still be billed.” A stale result reads “Your notes changed after this rehearsal.” A missing part reads “Four answer sets are available here; another rehearsal could not supply its lines.” Use measured counts, never a model's guess at percent complete. Show the reading view before asking the user to inspect developer files.
