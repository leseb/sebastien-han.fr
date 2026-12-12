---
title: The War for Open Source Clouds
date: 2012-05-08 21:26:00
slug: the-war-for-open-source-clouds
draft: false
categories: ["ceph"]
tags: ["ceph"]
---

![OpenStack VS Cloudstack](/images/openstack-vs-cloudstack.png)

Little study about the recent release of CloudStack as Apache Licence. Little battle between OpenStack and CloudStack, FIGHT!

<!--more-->

<h2>Overview</h2>

<div class="table-scroll" id="tableWrapper">
<table id="vsTable">
<tr><th scope="col"></th><th scope="col">OpenStack</th><th scope="col">CloudStack</th></tr>
<tr><th scope="row">Started</th><td>2010</td><td>2008</td></tr>
<tr><th scope="row">Langage</th><td>Python</td><td>Java</td></tr>
<tr><th scope="row">Release cycle</th><td>6 months</td><td>6 months</td></tr>
<tr><th scope="row">Current version</th><td>5</td><td>3</td></tr>
<tr><th scope="row">Licensing</th><td>Apache</td><td>Apache</td></tr>
<tr><th scope="row">Category</th><td>Framework</td><td>Cloud operating system</td></tr>
<tr><th scope="row">Lead by</th><td>Community</td><td>Citrix</td></tr>
<tr><th scope="row">Driven by</th><td>Rackspace</td><td>Citrix</td></tr>
<tr><th scope="row">Contributors</th><td>160</td><td>16</td></tr>
<tr><th scope="row">Site</th><td>http://www.openstack.org</td><td>http://www.cloudstack.org</td></tr>
</table>
</div>

<br />

<h2>Distro ready</h2>

<div class="table-scroll">
<table>
<tr><th scope="col"></th><th scope="col">OpenStack</th><th scope="col">CloudStack</th></tr>
<tr><th scope="row">Ubuntu</th><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">Debian</th><td>Yes</td><td>No</td></tr>
<tr><th scope="row">OpenSUSE</th><td>Yes</td><td>No</td></tr>
<tr><th scope="row">REHL</th><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">CentOS</th><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">Fedora</th><td>Yes</td><td>No</td></tr>
</table>
</div>

<br />

<h2>Core components</h2>
<div class="table-scroll">
<table>
<tr><th scope="col">OpenStack</th><th scope="col">CloudStack</th></tr>
<tr><td>Nova</td><td> All-in-one</td></tr>
<tr><td>Swift</td><td>One cloud management machine</td></tr>
<tr><td>Glance</td><td>X hypervisors nodes</td></tr>
<tr><td>Keystone</td><td></td></tr>
<tr><td>Horizon</td><td></td></tr>
</table>
</div>

<br />

<h2>Hypervisor support</h2>

<div class="table-scroll">
<table>
<tr><th scope="col"></th><th scope="col">OpenStack</th><th scope="col">CloudStack</th></tr>
<tr><th scope="row">KVM</th><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">VmWare</th><td>Yes</td><td>Yes</td></tr>
<tr><th scope="row">Xen</th><td>Partial</td><td>Yes</td></tr>
<tr><th scope="row">Oracle VM</th><td>No</td><td>Yes</td></tr>
<tr><th scope="row">Hyper-V</th><td>No</td><td>Yes</td></tr>
<tr><th scope="row">XenServer</th><td>No</td><td>Yes</td></tr>
<tr><th scope="row">Xen Cloud Platform</th><td>No</td><td>Yes</td></tr>
</table>
</div>

<br />

<h2>Relevant Features</h2>
<div class="table-scroll">
<table>
<tr><th scope="col">OpenStack</th><th scope="col">CloudStack</th></tr>
<tr><td>Mature object storage (swift)</td><td>Out-of-the-box</td></tr>
<tr><td>Nova core fairly stable</td><td>Robust compute core</td></tr>
<tr><td>Hype</td><td>Well documented</td></tr>
<tr><td>Trendy marketing impact</td><td>Rich Management User Interface (company/customer side) </td></tr>
<tr><td></td><td>Native AWS API set</td></tr>
</table>
</div>

<br />

<h2>Biggest Lacks</h2>
<div class="table-scroll">
<table>
<tr><th scope="col">OpenStack</th><th scope="col">CloudStack</th></tr>
<tr><td>Networking management, will be solved with Quantum in Folsom release</td><td>No object storage</td></tr>
<tr><td></td><td>Less attention and participation than OpenStack</td></tr>
<tr><td></td><td>Community</td></tr>
</table>
</div>

<br />

<h2>Community statistics</h2>
<div class="table-scroll">
<table>
<tr><th scope="col"></th><th scope="col">OpenStack</th><th scope="col">CloudStack</th></tr>
<tr><th scope="row">Forum total posts</th><td>1853</td><td>4241</td></tr>
<tr><th scope="row">Forum total topics</th><td>458</td><td>1247</td></tr>
<tr><th scope="row">Forum total users</th><td>633</td><td>8269</td></tr>
<tr><th scope="row">Mailing list messages</th><td>9604</td><td>539</td></tr>
<tr><th scope="row">Mailing list active members</th><td>2907</td><td>???</td></tr>
</table>
</div>

##What’s next?##

OpenStack cloud gains version, loses Citrix

* Experts immediately said that there is no big impact for OpenStack
* OpenStack Swift win!
* OpenStack breakthrough for Folsom release ? (Quantum addition) 

[http://gigaom.com/cloud/5-takeaways-from-the-cloudstack-openstack-dustup/]()

<br />

---

<br />

#CloudStack released as Apache license

## About the recent CloudStack license release

This action was well planned by Citrix and has several goals:

* Attract new contributors and developers
* Increase the product visibility
* Big boost for the developments and community

##Why now?

* Eclipsing the new release of OpenStack
* 2 weeks after the Amazon and Eucalyptus partnership ; joined forces to lock public and private cloud
* Citrix officials said during a conference call they wanted a platform that would embrace Amazon Web Services, the market-leading IaaS provider, and they did not believe OpenStack does that.

##Citrix evil plan?

By releasing CloudStack has Apache license Citrix fractured the open-source cloud alliance against Amazon and in the meantime abandoned the Olympus project

* Increase adoption of his platform
* AWS API win!
* Rise of the XenServer?

But what Citrix will do after many years of adoption? (if CloudStack overcame OpenStack)

Bad future scenario

> At the end you will be able to run your critical applications in your private cloud using CloudStack under an OpenStack swift layer (funny), from time to time you will need extra instances or simply need to run a public cloud. De facto you will use both AWS API and Eucalyptus tools to manage it. Eucalyptus tools will help you to migrate your workloads between your CloudStack private cloud and Amazon Web Services. This will bring you facilities to create, manage and maintain your hybrid cloud.


Note: The tables were created with Compare Ninja
