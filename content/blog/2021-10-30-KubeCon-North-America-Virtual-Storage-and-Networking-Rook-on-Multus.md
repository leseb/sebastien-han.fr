---
title: "KubeCon North America Virtual: Storage and Networking: Rook on Multus"
date: 2021-10-14 14:58:55
slug: KubeCon-North-America-Virtual-Storage-and-Networking-Rook-on-Multus
description: "Compare host networking and Multus for Rook-Ceph. See how to separate client and replication traffic, then watch the KubeCon talk."
seoTitle: "Rook-Ceph networking with Multus on Kubernetes"
draft: false
categories: ["presentation"]
tags: ["rook", "ceph"]
lastmod: 2026-12-12
---

When a Ceph OSD recovers data after a disk replacement, that traffic can compete with application reads and writes. In this KubeCon talk, Rohan Gupta and I compare host networking with Multus for Rook-Ceph on Kubernetes.

<!--more-->

## Which traffic needs its own network?

A Ceph client uses the public network to reach monitors and OSDs. OSDs can use a separate cluster network for replication, recovery and heartbeats. Here, “public” means client-facing within the deployment.

```text
Client ── public network ──► OSD A
                               │
                        cluster network
                               │
                               ▼
                             OSD B
```

| Choice | When it fits | What to check |
| --- | --- | --- |
| Host networking | The hosts already have the routes and interfaces Ceph needs. | Check address selection and port availability on each host. |
| Multus | Storage pods need additional interfaces on specific networks. | Confirm each participating node can attach to those networks and clients can reach the public addresses. |

Two logical networks can still share one physical link. Before attributing a throughput change to Multus, check which NIC and switch port carry each flow during recovery.

For example, on a cluster with dedicated replication NICs, trace a client write to the primary OSD and then trace the replica writes between OSDs. Only the second leg should use the dedicated cluster network. Compare that layout with the [shared and separate switches in my Ceph benchmarks](/blog/2012/08/26/ceph-benchmarks/).

## Recording and slides

The examples in the recording are from October 2021. Check the [Rook network provider documentation](https://rook.io/docs/rook/latest/CRDs/Cluster/network-providers/) for the prerequisites and configuration supported by your release.

{{< youtube zIS5qaG_HRw >}}

If the slides don't render properly in the web viewer, please download them:

{{< pdf "/down/Storage_and_networking_Rook-Ceph_on_Multus_SebastienHan_RohanGupta_101321_v1.pdf" >}}
