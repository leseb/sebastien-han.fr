---
title: Quantum plugin comparison
date: 2012-09-28 11:23:00
slug: quantum-plugin-comparison
draft: false
categories: ["ceph"]
tags: ["ceph"]
---

![Quantum plugin comparison](/images/quantum-plugin.jpg)

Folsom has been released, it's probably time for some of you to deploy OpenStack. This is a follow up to the article titled [From nova-network to Quantum](http://www.sebastien-han.fr/blog/2012/09/25/from-nova-network-to-quantum/). One of the main question with Folsom is: which Quantum plugin should I use? The answer could be in this article! Another article co-written with [Emilien Macchi](http://my1.fr/). Deep dive into the available plugins in Quantum for OpenStack Folsom.

<!--more-->

First, the big picture of the plugins available.

<h2> Overview</h2>


<div class="table-scroll" id="tableWrapper">
<table id="vsTable">
<tr><th scope="col">Networking Solution</th><th scope="col">Quantum Plugin</th><th scope="col">Company / Organization</th><th scope="col">License</th><th scope="col">Essex ready</th><th scope="col">Folsom ready</th><th scope="col">Plugin available via</th></tr>
<tr><th scope="row">
<a href="http://floodlight.openflowhub.org" target="_blank">Floodlight OpenFlow Controller</a>
</th><td><a href="https://github.com/floodlight/quantum-restproxy" target="_blank">restproxy</a></td><td>BigSwitch + Community</td><td>Apache 2.0</td><td>Yes</td><td>No</td><td>git</td></tr>
<tr><th scope="row">
<a href="http://www.bigswitch.com/" target="_blank">BigSwitch Controller</a>
</th><td><a href="https://github.com/floodlight/quantum-restproxy" target="_blank">restproxy</a></td><td>BigSwitch</td><td>Commercial</td><td>Yes</td><td>Partial ?</td><td>git</td></tr>
<tr><th scope="row">
<a href="http://www.midokura.com/midonet/" target="_blank">Midonet</a>
</th><td><a href="https://github.com/midokura/midonet-openstack" target="_blank">midonet openstack</a></td><td>Midokura</td><td>Commercial</td><td>Yes</td><td>No Soon</td><td>git</td></tr>
<tr><th scope="row">
<a href="http://nicira.com/en/network-virtualization-platform" target="_blank">Network Virtualization Plateform</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/nicira" target="_blank">Nicira</a></td><td>Nicira / VMware</td><td>Commercial</td><td>Yes</td><td>Yes</td><td>git / ubuntu-repo</td></tr>
<tr><th scope="row">
<a href="http://openvswitch.org" target="_blank">Open-vSwitch</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/openvswitch" target="_blank">OVS Plugin</a></td><td>Community</td><td>Apache 2.0</td><td>Yes</td><td>Yes</td><td>git / ubuntu-repo</td></tr>
<tr><th scope="row">
<a href="http://www.cisco.com/en/US/products/ps9402/index.html" target="_blank">Cisco Nexus, Cisco UCS blade Server</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/cisco" target="_blank">Cisco Plugin</a></td><td>Cisco</td><td>Commercial</td><td>Yes</td><td>Yes</td><td>git / ubuntu-repo</td></tr>
<tr><th scope="row">
<a href="http://www.linuxfoundation.org/collaborate/workgroups/networking/bridge" target="_blank">Linux Bridge</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/linuxbridge" target="_blank">LinuxBridge</a></td><td>Community</td><td>GPL</td><td>Yes</td><td>Yes</td><td>git / ubuntu-repo</td></tr>
<tr><th scope="row">
<a href="https://github.com/trema/trema" target="_blank">Trema with Sliceable Switch or any OpenFlow Controller</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/nec" target="_blank">NEC</a></td><td>NEC</td><td>Apache 2.0</td><td>Yes</td><td>Yes</td><td>git / ubuntu-repo</td></tr>
<tr><th scope="row">
<a href="http://osrg.github.com/ryu/" target="_blank">Ryu Operating System</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/ryu" target="_blank">RYU Plugin</a></td><td>OSRG</td><td>Apache 2.0</td><td>Yes</td><td>Yes</td><td>git / ubuntu-repo</td></tr>
</table>
</div>

<br />
<br />

Then a comparison between all features:

<h2>FEATURES</h2>


<div class="table-scroll">
<table>
<tr><th scope="col">Networking Solution</th><th scope="col">Quantum Plugin</th><th scope="col">Use OpenFlow</th><th scope="col">Overlay tunneling</th><th scope="col">L2 Isolation</th><th scope="col">L3 routing</th><th scope="col">Load Balancing</th><th scope="col">High Availability</th><th scope="col">Firewalling</th><th scope="col">QoS</th><th scope="col">Rate limiting</th><th scope="col">Metering</th><th scope="col">Monitoring</th><th scope="col">IDS / IPS</th></tr>
<tr><th scope="row">
<a href="http://floodlight.openflowhub.org" target="_blank">Floodlight OpenFlow Controller</a>
</th><td><a href="https://github.com/floodlight/quantum-restproxy" target="_blank">restproxy</a></td><td>Yes</td><td>Yes</td><td>Yes with OpenFlow</td><td>No</td><td>Yes</td><td>No</td><td>No</td><td>No</td><td>No</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">
<a href="http://www.bigswitch.com/" target="_blank">BigSwitch Controller</a>
</th><td><a href="https://github.com/floodlight/quantum-restproxy" target="_blank">restproxy</a></td><td>Yes</td><td>Yes</td><td>Yes with OpenFlow</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Partial</td><td>Partial</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">
<a href="http://www.midokura.com/midonet/" target="_blank">Midonet</a>
</th><td><a href="https://github.com/midokura/midonet-openstack" target="_blank">midonet openstack</a></td><td>Yes</td><td>Yes</td><td>Yes Speaks to the OVS kernel module directly</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">
<a href="http://nicira.com/en/network-virtualization-platform" target="_blank">Network Virtualization Plateform</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/nicira" target="_blank">Nicira</a></td><td>Yes</td><td>Yes</td><td>Yes with OpenFlow</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">
<a href="http://openvswitch.org" target="_blank">Open-vSwitch</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/openvswitch" target="_blank">OVS Plugin</a></td><td>Yes</td><td>Yes</td><td>Yes with OpenFlow or VLAN</td><td>Partial static</td><td>Yes</td><td>No</td><td>Partial limited to one VIF per VM</td><td>Partial Manually</td><td>Partial Manually</td><td>No</td><td>No</td><td>No</td></tr>
<tr><th scope="row">
<a href="http://www.cisco.com/en/US/products/ps9402/index.html" target="_blank">Cisco Nexus, Cisco UCS blade Server</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/cisco" target="_blank">Cisco Plugin</a></td><td>No (not yet)</td><td>Yes</td><td>Yes with VLAN</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Yes</td><td>Partial ?</td><td>Yes</td><td>Partial ?</td></tr>
<tr><th scope="row">
<a href="http://www.linuxfoundation.org/collaborate/workgroups/networking/bridge" target="_blank">Linux Bridge</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/linuxbridge" target="_blank">LinuxBridge</a></td><td>No</td><td>No</td><td>Yes with VLAN</td><td>Yes</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td></tr>
<tr><th scope="row">
<a href="https://github.com/trema/trema" target="_blank">Trema with Sliceable Switch or any OpenFlow Controller</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/nec" target="_blank">NEC</a></td><td>Yes</td><td>Yes</td><td>Yes with OpenFlow</td><td>Yes</td><td>Partial only NEC product OpenFlow controller</td><td>Partial only NEC product OpenFlow controller</td><td>Yes packetfilter extension API</td><td>No</td><td>Partial manually</td><td>Partial manually</td><td>No</td><td>No</td></tr>
<tr><th scope="row">
<a href="http://osrg.github.com/ryu/" target="_blank">Ryu Operating System</a>
</th><td><a href="https://github.com/openstack/quantum/tree/master/quantum/plugins/ryu" target="_blank">RYU Plugin</a></td><td>Yes</td><td>Yes</td><td>Yes with OpenFlow</td><td>Yes</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td><td>No</td></tr>
</table>
</div>

<br >

More information:

* About Big Switch: there is a support for applications beyond network virtualization, Open APIs northbound, and support for physical switches.

<br />

As you can see some cell are filled with question mark. It's because we didn't find any information. We appreciate any input, which helps to entirely fulfill this table. Don't hesitate to leave a comment!

<br />

> This article showed a large panel of plugins for Quantum. I didn't really follow the Quantum development. To be honest it was a little bit unclear for me. Writing this table with my French friend Emilien gave me a good understanding of the topic. We expect that this will be the same for you readers ;-). Finally we sincerely hope that this article will help anyone who wants to go with Folsom + Quantum to choose the plugin which best suit their needs.
