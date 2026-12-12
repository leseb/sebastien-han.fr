---
title: Handling provider failures during LLM streaming
description: "Trace a broken LLM stream before and after the first token. Test what a client sees when a gateway retries, closes a stream or reports partial output."
date: 2026-12-12 09:20:00
slug: streaming-provider-failures
draft: true
tags: ["rust", "ai"]
---

An LLM answers “The train leaves at” and the connection closes. A second provider answers “Departure is at 08:15.” If the gateway forwards both attempts as a single stream, the user reads “The train leaves atDeparture is at 08:15.”

Both attempts might look reasonable in separate logs. The bug only becomes obvious when you read what arrived at the client.

<!--more-->

## Three moments to test

The first token is a useful milestone for measuring latency. For recovery, I also want to know when the gateway sent the HTTP status and whether it has already forwarded any events.

| Failure | What the client has seen | Policy to test |
| --- | --- | --- |
| Connection refused before sending the request | Nothing | Try an eligible endpoint within the request deadline and attempt limit. |
| Upstream disconnect after downstream headers | HTTP 200, no events | The status is committed. Report failure in the stream if the protocol allows it, or terminate the stream. |
| Disconnect after a text delta | HTTP 200 and a partial answer | Preserve the partial answer, mark the attempt incomplete and avoid silently appending another generation. |

These are proposed behaviors for a gateway. Check the actual implementation against your client protocol. A request can also reach the provider and incur cost before the first byte comes back. With tools involved, repeating the attempt can repeat an action.

## Reproduce the client-side mistake

Here is a deliberately small event stream. The event names belong to this example. Each blank line ends one event.

```text
event: delta
data: {"text":"The train leaves at"}

```

Close the connection at that point. A reader that treats any end of file as success will save an incomplete answer. A reader that waits for an explicit completion event can distinguish the failure from a short but valid answer.

Here’s a minimal Rust reader for the example. It accepts a single event name per record, LF line endings and an empty line after each record. It ignores the payload to focus on delivery. Use a full SSE parser for production traffic.

```rust
use std::io::{self, BufRead};

fn read_attempt(input: impl BufRead) -> io::Result<(usize, bool)> {
    let mut deltas = 0;
    let mut event = String::new();
    for line in input.lines() {
        let line = line?;
        if let Some(name) = line.strip_prefix("event: ") {
            event = name.to_owned();
        } else if line.is_empty() {
            match event.as_str() {
                "delta" => deltas += 1,
                "complete" => return Ok((deltas, true)),
                _ => {}
            }
            event.clear();
        }
    }
    Ok((deltas, false))
}

#[test]
fn transport_boundaries_do_not_change_completion() {
    use std::io::Read;
    let delta = b"event: delta\ndata: {\"text\":\"The train leaves at\"}\n\n";
    for cut in 0..=delta.len() {
        let chunks = delta[..cut].chain(&delta[cut..]);
        assert_eq!(read_attempt(chunks).unwrap(), (1, false));
    }
    let complete = delta.as_slice().chain(&b"event: complete\ndata: {}\n\n"[..]);
    assert_eq!(read_attempt(complete).unwrap(), (1, true));
}
```

Save this as `stream.rs` and run `rustc --test stream.rs -o stream-test && ./stream-test`. The test splits a record at every byte boundary, including the middle of the JSON and the gap between the two newlines. Each split produces exactly one delta. Only the second fixture completes. A transport chunk can contain half an event or several events.

## Account for both attempts

Suppose a request has a 1,000-token output allowance. The first attempt reports 240 output tokens before a failure. Under a shared allowance the second attempt can spend at most 760. If the first attempt never reported usage, keep it marked unknown. Zero would imply that you know the failed generation was free.

For each attempt, record the request ID, attempt number, selected cluster, time to first event, terminal state and whether usage was reported. Compare that with a client capture. A single HTTP 200 in the access log cannot tell you whether the last event arrived.

To trace the earlier decisions, see {{< series-link "2026-12-12-routing-models-across-providers" "model routing across providers" >}} and {{< series-link "2026-12-12-building-an-ai-gateway-in-rust" "the Rust gateway walkthrough" >}}.
