---
title: "Skyline Configuration on Quantum Spark Appliances"
type: reference
domain: checkpoint
slug: web-sc1-checkpoint-com-configuration-on-quantum-spark-htm
tier: reference
source: https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-AG/Configuration-on-Quantum-Spark.htm
family: web-sc1-checkpoint-com
documentKind: "Web"
abstract: "﻿ CCSE https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x Skyline Configuration on Quantum Spark Appliances Video Tutorial | | Note - This video was created for Check Point Servers that run Gaia OS. Ignore these video part"
---

# Skyline Configuration on Quantum Spark Appliances

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-AG/Configuration-on-Quantum-Spark.htm (capture: 2026-03-09, via commoncrawl).
> Cite as `web:https://sc1.checkpoint.com/documents/Appliances/Skyline/Content/Topics-AG/Configuration-on-Quantum-Spark.htm (Check Point product documentation portal (admin guides, static WebHelp), fetched 2026-03-09)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

﻿

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Skyline Configuration on Quantum Spark Appliances

## Video Tutorial

|

|

Note - This video was created for Check Point Servers that run Gaia OS.

Ignore these video parts:

-

06:39 Firewall pre-requisite / hotfix support

-

06:56 Configure firewall to send monitoring data

Watch a brief video tutorial on how to install and configure Skyline:

## Step 1 - Install the Prometheus Server

|

|

Note - Skip this step if you have already installed the Prometheus Server

Procedure

Installing a Prometheus Server

To install a Prometheus Server on the external server, refer to [the Prometheus installation instructions](https://prometheus.io/docs/introduction/first_steps/) for the various platforms.

Prometheus Server Default URL

|

`http://localhost:9090`

Configuring a Prometheus Server

1.

**Mandatory:** On the Prometheus Server, enable the flag "`--web.enable-remote-write-receiver`" to get metrics data from the Check Point Servers. Refer to [these Prometheus instructions](https://prometheus.io/docs/prometheus/latest/feature_flags/).
Note - The "`--web.enable-remote-write-receiver`" is a command-line flag used when starting a Prometheus server. It enables the Prometheus instance to act as a receiver for remote write requests.

2.

**Optional:** Use TLS Encryption and Basic authentication to secure the connection between the Prometheus Server and the OpenTelemetry Collector.

Instructions

The Prometheus Server and OpenTelemetry Collector support Transport Layer Security (TLS) encryption for their connection. Refer to [these Prometheus instructions](https://prometheus.io/docs/guides/tls-encryption/).

Check Point also requires you to enable basic authentication to make the security bi-directional, refer to [these Prometheus instructions](https://prometheus.io/docs/guides/basic-auth/).

TLS configuration has two main components:

-

A pair of a Key and a Certificate, used to encrypt your communication.

-

(Optional) Certificate Authority (CA) that you trust, used to verify and trust the certificate of the other endpoint with which you communicate. If the certificate of the other endpoint is unknown to the CA, the communication is rejected.

You can create these certificates:

-

CA-signed certificates: You create a key and a certificate request, which is then signed by the CA.

-

Self-signed certificates: You create a key and a certificate that is signed by the user.

The steps below describe a self-signed certificate.

To configure TLS, you must create two pairs of a key and a certificate on the Prometheus Server:

1.

Create a self-signed certificate and a private key on the Prometheus Server:

1.

Create the file called `openssl.conf` with the template below.

Enter the applicable information in the "`[ dn ]`" and "`[ alt_names ]`" sections.

|

|

Important - The Prometheus Server and the OpenTelemetry Collector must have different hostnames and IP addresses.

Template:

|

```
[ req ]
default_bits = 4096
default_md = sha256
req_extensions = v3_req
distinguished_name = dn
prompt = no

[ v3_req ]
subjectAltName = @alt_names

[ dn ]
C = <Country Name>
ST = <State Or Province Name>
L = <Locality>
O = <Organization>
OU = <Organization Unit>
CN = <Common Name>

[ alt_names ]
DNS = <HOSTNAME>
IP = <IP ADDRESS>
```

2.

Generate the key and certificate pair on any Gaia OS server (in the Expert mode):

|

`cpopenssl req -x509 -newkey rsa:4096 -nodes -config openssl.conf -keyout mykey.key -out mycert.crt -extensions v3_req`

This command creates two files in the current working directory:

-

`mykey.key`

-

`mycert.crt`

Move these two files from the Gaia OS server to the Prometheus Server.

2.

Use the newly generated key and certificate file to configure TLS on the Prometheus Server in the `web-config.yaml` configuration file (**you may need to create this file**).

Example of a `web-config.yaml` file:

|

```
tls_server_config:
key_file: /home/admin/mykey.key
cert_file: /home/admin/mycert.crt
```

## Step 2 - Install the Grafana Server

|

|

Note - Skip this step if you have already installed the Grafana Server.

Procedure

Installing a Grafana Server

To install a Grafana Server on the external server, refer to [the Grafana installation instructions](https://grafana.com/docs/grafana/latest/installation/).

|

|

Note - You can install the Grafana Server on the same server that contains your Prometheus Server instance.

Grafana Server Default URL

|

`http://localhost:3000`

Configuring a Grafana Server (connecting Data-source and Dashboards)

1.

Log in to Grafana and add a new Prometheus Data Source with the Prometheus Server you created.

On the side panel, click > > click the button > select the data source.

Make sure to mark the Prometheus data source as .

Example:

2.

Import the Check Point Grafana dashboard to start monitoring your environment.

On the side panel, click > > upload the applicable JSON file for a dashboard.

Example:

3.

You can modify the existing dashboards or create new dashboards according to your needs.

To see a full description of all the data exposed by Skyline, see Skyline Metrics Repository.

Example:

## Step 3 - Install the OpenTelemetry Agent and OpenTelemetry Collector on the Quantum Spark Appliance

Procedure

The Quantum Spark Appliance must be connected to the Internet.

If the Quantum Spark Appliance is connected to the Internet and you enable the Skyline feature, then:

-

The appliance automatically downloads the OpenTelemetry Agent (`OtlpAgent`) and the OpenTelemetry Collector (`CPotelcol`) packages.

-

The appliance automatically downloads the latest version of the OpenTelemetry Agent package each night.

## Step 4 - Configure OpenTelemetry Collector on the Quantum Spark Appliance to work with the Prometheus Server

You can configure the required settings in WebUI or in Gaia Clish.

Procedure in WebUI

1.

From the left navigation panel, click .

2.

In the section, click the page.

3.

Select .

4.

In the field, enter the full path of the receiver endpoint on your monitoring server.

Example:

|

`https://192.168.33.44:9090/api/v1/write`

5.

**Optional:** In the section, enter the username and password to connect to your monitoring server.

6.

**Optional:** In the section, upload the CA certificate of your monitoring server:

1.

Click .

2.

Click .

3.

Select the certificate file and click .

4.

Click to examine the certificate and click .

5.

Click .

7.

**Optional:** Click to make sure the correct server and credentials were entered.

8.

In the bottom right corner of this page, click .

Procedure in Gaia Clish

Syntax:

|

```
set open-telemetry
cert-base64-encoding "<*Base64-Certificate-String*>"
is-active {on | off}
password <*Password*>
url <*Full URL*>
username <*Username*>
```

|

```
show open-telemetry

```

Syntax Parameters:

|

Parameter

|

Description

|

`cert-base64-encoding`

|

The Base64-encoded Certificate String for the CA certificate of your monitoring server.

This is the string that appears in a certificate file between the line "`BEGIN CERTIFICATE`" and the line "`END CERTIFICATE`" (if you take this string from the file, you need to remove the line breaks).

Example:

|

```
-----BEGIN CERTIFICATE-----
MIICRzCCAbCgAwIBAg
...(truncated)...
H2IZALydA87zbag=
-----END CERTIFICATE-----
```

|

`is-active`

|

Enables (`on`) or disables (`off`) the Skyline OpenTelemetry service.

|

`password`

|

Specifies the password on your monitoring server.

|

`url`

|

Specifies the full path of the receiver endpoint on your monitoring server.

Example: `https://192.168.33.44:9090/api/v1/write`

|

`username`

|

Specifies the username on your monitoring server.

Instructions:

1.

Configure the required settings:

|

`set open-telemetry url "https://192.168.33.44:9090/api/v1/write" username myuser1 password mypassword1 cert-base64-encoding "MIICRzCCAbCgAwIB...(truncated)...H2IZALydA87zbag=" is-active on`

2.

Examine the configuration:

|

`show open-telemetry`

## Step 5 - Configure Access Policy

You must make sure your Access Policy allows the connection from the Quantum Spark Appliance to the Prometheus Server to send the exported metrics.

On a Locally Managed Quantum Spark Appliance:

You must configure the required settings in WebUI or in Gaia Clish.

See the:

-

*[R81.10.X Quantum Spark Locally Managed Administration Guide for 1500, 1600, 1800, 1900, 2000 Appliances](https://sc1.checkpoint.com/documents/SMB_R81.10.X/AdminGuides_Locally_Managed/EN/Default.htm)*.

-

*[R81.10.X Quantum Spark CLI Reference Guide for 1500, 1600, 1800, 1900, 2000 Appliances](https://sc1.checkpoint.com/documents/SMB_R81.10.X/CLI/EN/Default.htm)*.

On a Centrally Managed Quantum Spark Appliance:

You must configure the required rule on the Management Server (in SmartConsole or with Management API) and install the policy.

See the:

-

*[R81.10.X Quantum Spark Centrally Managed Administration Guide for 1500, 1600, 1800, 1900, 2000 Appliances](https://sc1.checkpoint.com/documents/SMB_R81.10.X/AdminGuides_Centrally_Managed/EN/Default.htm)*.

-

*[Quantum Security Management Administration Guide](https://support.checkpoint.com/product/184#q=%22Security%20Management%20Administration%20Guide%22&f-commonsource=C.%20Documentation)* for your version.

-

*[Check Point Management API Reference](https://sc1.checkpoint.com/documents/latest/APIs/index.html)*.

07 December 2025 [© 2022 - 2025 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
