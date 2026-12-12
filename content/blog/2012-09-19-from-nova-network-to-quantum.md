---
title: From nova-network to quantum
date: 2012-09-25 14:59:00
slug: from-nova-network-to-quantum
draft: false
categories: ["ceph"]
tags: ["ceph"]
---

![From nova-network to quantum](/images/from-nova-network-to-quantum.jpg)

Before starting anything I'd like highlight the fact that this article was co-written with [Emilien Macchi](http://my1.fr/), who has a better expertise on Quantum that I do. In this article, we focused on both aspects of `nova-network` and `quantum`. We did **not** want to compare the two or similarly make them take each other head-on. This article is just a step back about the state of the networking in OpenStack. Basically what did we lose and what did we gain?

<!--more-->

We are **always** in a bad timeline... To be honest I am. It's time for building our Cloud and Folsom is about to be released this thursday (27th). But the point is, my knowledge of ESSEX is way better than Folsom. I needed to clarify and learned how quantum works. Is it a good solution according to our setup? A lot of questions popped into my mind. Some thoughts that I'd like to share with you, community :).

<br />
<br />

<h2>OVERVIEW </h2>


<div class="table-scroll" id="tableWrapper">
<table id="vsTable">
<tr><th scope="col"></th><th scope="col">Dashboard support</th><th scope="col">Dashboard Floating IP</th><th scope="col">Multi host</th><th scope="col">VLAN</th><th scope="col">Support</th><th scope="col">Basic networking (Flat and Flat DHCP)</th><th scope="col">Use case</th><th scope="col">Tunneling</th><th scope="col">Scalability</th><th scope="col">SDN</th><th scope="col">Sec groups</th></tr>
<tr><th scope="row">Quantum</th><td>Yes</td><td>No will be backported to stable/folsom</td><td>No</td><td>Yes</td><td>Essex : Quantum V1 / Folsom : Quantum V2</td><td>Yes</td><td>Advanced L2 Isolation, Automated routing, Highest security, SDN ready</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes but for 1 NIC, and without namespaces</td></tr>
<tr><th scope="row">Nova Network</th><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td><td>In Essex : Quantum V1 / In Folsom : use nova-network OR quantum V2</td><td>Yes</td><td>Basic VLAN Isolation, Basic IPAM with Melange</td><td>No</td><td>No</td><td>No</td><td>Yes</td></tr>
</table>
</div>
<br />
<br />
<br />

> This article did not set out to compare the two or similaly make them take each other head-on. However, if this had been the case, some of you would have put your money on `nova-network` because it's difficult to justify the benefit of Quantum  if they don’t need advanced networking. Furthermore for the people who use Folsom, it's not a mandatory requirement, which is a good decision made by the project developers. Also note that the gap between nova-network and quantum is pretty huge, people who want VLAN can simply use nova-network. At this point it's more a scabality limitation. We both sincerely hope that you'll find this article useful, more articles about Quantum are coming before Folsom official release, so stay tuned ;-)

One more thing, we truly advice you to have a look at this [discussion on the OpenStack Dev ML](http://www.gossamer-threads.com/lists/openstack/dev/18373) launched by Dan Wendlandt, PTL Quantum.
