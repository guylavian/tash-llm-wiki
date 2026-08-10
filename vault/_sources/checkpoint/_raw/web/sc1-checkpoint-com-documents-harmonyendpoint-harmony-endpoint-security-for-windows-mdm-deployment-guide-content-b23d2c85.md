

CCSE

https://training-certifications.checkpoint.com/#/courses/Check%20Point%20Certified%20Expert%20(CCSE)%20R80.x

# Manual Deployment

Harmony Endpoint service integrates with VMware Workspace ONE UEM through the VMware Portal.

## Preparing the Harmony Endpoint Client Windows Package for Installation

Before you can deploy VMware VMware Workspace ONE UEM on Harmony Endpoints, it is necessary to create a MSI file on the endpoint. MSI provides a comprehensive and a standardized framework for the installer, which includes the uninstall and built-in features and options for silent running with standardized GUI that you trigger remotely.

To configure Harmony Endpoint:

1.

Log in to Infinity Portal and go to the Harmony Endpoint Administrator Portal.

2.

Go to and select .

Or, click > > and select .

3.

Select the necessary and for Windows.

4.

Click . The `EndpointSetup.exe` file downloads.

5.

Run this command to create an MSI file from the downloaded `EndpointSetup.exe`:

Copy

```
EndpointSetup.exe /CreateMSI
```

The `EPS.msi` file is created.

## Creating the Harmony Endpoint App in VMARE VMware Workspace ONE UEM

After you created the MSI file on the Harmony Endpoint, follow these steps to configure the VMware side.

To configure VMARE VMware Workspace ONE UEM:

1.

Go to the VMware Workspace ONE UEM console > > > .

The window opens.

2.

Below :

1.

Select .

2.

Click > select .

The Add Application window opens.

3.

Enter Check Point Software (Technology) in the

4.

Click >  and select the `EPS.msi` file.

5.

Click > .

6.

, keep as the default.

The window opens.

7.

In the Distribution window, enter the necessary Assignment information:

-

- Enter a name

-

- Enter a name

-

- Select a deployment start date

-

- Auto

-

- Off

-

- Off

-

- On

8.

Click . [not Create??]

9.

Click .

The Check Point Endpoint Client shows in >  > .

|

|

Note - To see the installation status, go to > .

02 January 2024 [© 2022 - 2024 Check Point Software Technologies Ltd.](https://www.checkpoint.com/copyright/)
