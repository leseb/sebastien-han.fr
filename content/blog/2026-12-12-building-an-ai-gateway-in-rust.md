---
title: Building an AI gateway in Rust
description: "Trace a model request through a Rust AI gateway, from the public name to the backend socket. Run a small routing example and compare it with Praxis AI."
date: 2026-12-12 09:00:00
slug: building-an-ai-gateway-in-rust
draft: true
tags: ["rust", "ai"]
---

An application asks for `support`. The inference server knows that model as `support-v3`. Next week, the team serving the model wants to move half the traffic to new hardware. Which of those details should the application know?

I’d keep the client contract down to one name. The interesting part of building an AI gateway in Rust is deciding where that name stops being enough.

<!--more-->

## Follow one request

Suppose a client sends this body to `POST /v1/responses`.

```json
{"model":"support","input":"Where is my shipment?"}
```

The HTTP path tells us which operation the client wants. It tells us very little about where to send the request. Two clients using the same operation can request models running on entirely different infrastructure.

Here is the decision I want the gateway to make.

```text
POST /v1/responses       model = support
              │
              ▼
        model mapping      cluster = helpdesk
                           upstream model = support-v3
              │
              ▼
        load balancer      one healthy endpoint in helpdesk
```

A cluster groups interchangeable endpoints. If both machines serve the same model, adding the second machine should only change the cluster configuration. If the new hardware serves a different model revision, I want to make that change explicit in the mapping.

## Make the decision testable

Save this as `route.rs`. This small example starts after an HTTP handler has decoded the JSON. It uses a single static mapping so the decision fits in one test.

```rust
#[derive(Debug, PartialEq)]
struct Route<'a> {
    cluster: &'a str,
    model: &'a str,
}

fn route<'a>(path: &str, model: &'a str) -> Route<'a> {
    match (path, model) {
        ("/v1/responses", "support") => Route {
            cluster: "helpdesk",
            model: "support-v3",
        },
        _ => Route { cluster: "default", model },
    }
}

#[test]
fn same_name_different_operations() {
    assert_eq!(
        route("/v1/responses", "support"),
        Route { cluster: "helpdesk", model: "support-v3" }
    );
    assert_eq!(
        route("/v1/embeddings", "support"),
        Route { cluster: "default", model: "support" }
    );
}
```

Run it with `rustc --test route.rs -o route-test && ./route-test`.

The fallback borrows the original model string. The other branch returns two string literals. Neither decision allocates a new model name. That statement applies to this function alone. An HTTP implementation still has to read enough of the request to identify the model and serialize a changed body.

The fallback here assumes the default backend accepts the original request. If your application exposes a fixed catalog, decide separately what to do with an unknown name. Forwarding it blindly can turn a typo into an unexpected provider call.

## Connect it to a gateway

In [Praxis AI’s executable example](https://github.com/praxis-proxy/ai/blob/37ff72836c5c376c4d497fa2f78b9f81f1fd390c/examples/configs/model-to-provider.yaml), two filters divide the work. The first maps a model and path to a cluster and rewrites the upstream model. The second selects an endpoint. The example uses two local backends, which makes the decision easy to observe without sending a prompt to a hosted model.

I’d check three things in a test. Capture the request on the chosen backend, assert that the other backend received nothing, and inspect the response the application actually got. The last check matters because an upstream server can echo the internal model name.

The next article walks through {{< series-link "2026-12-12-routing-models-across-providers" "the exact mapping and fallback cases" >}}. Once an answer starts arriving, {{< series-link "2026-12-12-streaming-provider-failures" "a different set of rules applies to failures" >}}.
