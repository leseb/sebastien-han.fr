---
title: How AI gateways route requests across model providers
description: "Trace model_to_provider in Praxis AI. Compare exact matches, unknown models and provider errors, then check what the backend and client each receive."
date: 2026-12-12 09:10:00
slug: routing-models-across-providers
draft: true
tags: ["rust", "ai"]
---

If a model provider returns a 503, will a setting called `fallback_upstream` send the request to another provider? In Praxis AI’s `model_to_provider` filter, the answer is no. The filter makes that decision before any provider has answered.

<!--more-->

## A routing rule with two inputs

Take the [model mapping example](https://github.com/praxis-proxy/ai/blob/37ff72836c5c376c4d497fa2f78b9f81f1fd390c/examples/configs/model-to-provider.yaml). Here is the relevant part of its filter chain.

```yaml
- filter: model_to_provider
  fallback_upstream: fallback
  models:
    - model: claude-sonnet-4-5
      upstream: vertex
      target_model: claude-sonnet-4-5@20250929
      paths:
        - /v1/messages
        - /v1/messages/count_tokens
```

The cluster names in this example point at local test servers. Naming one of them `vertex` does not configure provider authentication or translate a protocol.

Send a request to count tokens before generating an answer. Both operations should agree on the model revision. That is why the mapping lists two paths.

| Request path | Client model | Selected cluster | Model seen upstream |
| --- | --- | --- | --- |
| /v1/messages | claude-sonnet-4-5 | vertex | claude-sonnet-4-5@20250929 |
| /v1/messages/count_tokens | claude-sonnet-4-5 | vertex | claude-sonnet-4-5@20250929 |
| /v1/messages | other | fallback | other |
| /v1/responses | claude-sonnet-4-5 | fallback | claude-sonnet-4-5 |

That last row is easy to miss. The name matches, but the operation falls outside the rule. A provider also has to understand the request format it receives. Changing the model field alone cannot convert a Responses request into a Messages request.

## Look at both ends

For the first row, the configured load balancer sends the rewritten request to the endpoint on port 9001. The endpoint on 9002 should see zero requests. The [integration test](https://github.com/praxis-proxy/ai/blob/37ff72836c5c376c4d497fa2f78b9f81f1fd390c/tests/integration/tests/suite/examples/model_to_provider.rs) captures that body and checks the unused backend too.

Now make the selected backend echo its model. The filter records the original ID in request metadata. A response adapter can use it, but the mapping by itself leaves the echoed `claude-sonnet-4-5@20250929` visible. This is worth testing if clients compare the response against their requested model.

## When should the route change?

A new endpoint serving the same revision belongs in the load balancer. A new public alias belongs in the mapping. A choice between ranked candidates calls for a different policy. For example, [intelligent_route](https://github.com/praxis-proxy/ai/blob/37ff72836c5c376c4d497fa2f78b9f81f1fd390c/docs/filters/routing/intelligent_route.md) reads candidate groups from a routing snapshot. The producer of that snapshot decides the ordering.

Back to the 503. At that point the mapping has already succeeded. Check the retry policy and which endpoints are eligible. If the client has received part of the answer, also check {{< series-link "2026-12-12-streaming-provider-failures" "where the stream failed" >}}.

For the smaller Rust example behind this split, see {{< series-link "2026-12-12-building-an-ai-gateway-in-rust" "Building an AI gateway in Rust" >}}.
