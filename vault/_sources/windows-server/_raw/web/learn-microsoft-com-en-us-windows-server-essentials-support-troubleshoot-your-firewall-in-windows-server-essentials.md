Skip to main content

This browser is no longer supported.

Upgrade to Microsoft Edge to take advantage of the latest features, security updates, and technical support.

[Download Microsoft Edge](https://go.microsoft.com/fwlink/p/?LinkID=2092881 ) [More info about Internet Explorer and Microsoft Edge](https://learn.microsoft.com/en-us/lifecycle/faq/internet-explorer-microsoft-edge) Read in English Read in English [Edit](https://github.com/MicrosoftDocs/windowsserverdocs/blob/main/EssentialsDocs/support/Troubleshoot-your-firewall-in-Windows-Server-Essentials.md)

# Troubleshoot your firewall in Windows Server Essentials

- Article
- 05/23/2022
- 2 minutes to read
-

>

Applies To: Windows Server 2016 Essentials, Windows Server 2012 R2 Essentials, Windows Server 2012 Essentials

If you experience problems with remote access, run the Repair Anywhere Access Wizard.

### To run the Repair Anywhere Access Wizard

1.

Open the Dashboard.

2.

Click **Settings**, click the **Anywhere Access** tab, and then click **Repair**.

3.

Follow the instructions in the Repair Anywhere Access Wizard.

If you are using an advanced network setup or using a non-Microsoft firewall, you may need to open additional ports on the firewall. The ports in the following table are registered with Internet Assigned Numbers Authority (IANA).

| Port Number | Description
| 65500 | Certificate web service
| 65510 and 65515 | Client computer deployment website
| 65520 | Web service for Mac client computers
| 65532 | Provider framework for server loopback communications
| 6602 | Provider framework for communication between the server and client computers

## See also

-

Use Remote Web Access

-

Manage Remote Web Access

-

Manage Anywhere Access

-

Manage Windows Server Essentials

-

Support Windows Server Essentials
