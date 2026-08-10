VMware vSphere SDKs and Tools 7.0 CHANGE VERSION Overview

- Release Notes **

- vSphere Web Services SDK Developer’s Setup Guide **

- vSphere Web Services SDK Programming Guide **

- CIM SMASH/Server Management API Programming Guide **

- VMware Storage Policy SDK Programming Guide **

- vCenter Single Sign-On Programming Guide **

- Using a Proxy with vSphere Virtual Serial Ports **

- Developing and Deploying vSphere Solutions, vServices, and ESXi Agents **

- vSphere Automation SDKs Programming Guide **

- Updated Information
- Introduction to the vSphere Automation SDKs **

- Components of the vSphere Automation Virtualization Layer **

- Retrieving Service Endpoints **

- Authentication Mechanisms **

- Accessing vSphere Automation Services **

- ESXi Hosts **

- Managing the Life Cycle of Hosts and Clusters **

- Virtual Machine Configuration and Management **

- Working with Content Libraries **

- Content Library Overview **

- Querying Content Libraries **

- Content Libraries **

- Library Items **

- Content Library Support for OVF and OVA Packages **

- Working with OVF and OVA Packages in a Content Library **

- Upload an OVF or an OVA Package from a URL to a Library Item **

- Upload an OVF or OVA Package from a Local File System to a Library Item **

- Python Example of Uploading an OVF Package to a Library Item from Your Local File System
- Python Example of Uploading an OVA Package to a Library Item

- Creating Virtual Machines and vApps from Templates in a Content Library **

- vSphere Tag Service **

- Managing Certificates **

- Configuring and Managing vSphere Native Key Provider **

- vSphere Trust Authority **

- vSphere with Tanzu Configuration and Management **

- vCenter Server Management Programming Guide **

- Developing Remote Plug-ins with the vSphere Client SDK **

- Developing Local Plug-ins with the vSphere Client SDK **

- vSphere SDK for Perl Installation Guide **

- vSphere SDK for Perl Programming Guide **

- Guest and HA Application Monitoring SDK Programming Guide **

- Virtual Disk Development Kit Programming Guide **

- Getting Started with ESXCLI **

- ESXCLI Concepts and Examples **

- OVF Tool User’s Guide **

- Documentation Legal Notice

Python Example of Uploading an OVF Package to a Library Item from Your Local File System This example is based on the ovf_import_export.py sample file.

# Python Example of Uploading an OVF Package to a Library Item from Your Local File System

This example is based on the ovf_import_export.py sample file. This example uses the steps that are described in the Upload an OVF or OVA Package from a Local File System to a Library Item procedure. For a complete and up-to-date version of the sample code, see the vsphere-automation-sdk-python VMware repository at GitHub.

```
...

# 1 - Create an empty library item to describe the VM/VApp.
item_model = library_client.ItemModel()
item_model.name = “ubuntu-vm”
item_model.description = “ubuntu 7.0”
item_model.library_id = my_library_id
item_model.type = “ovf”
client_token = str(uuid.uuid4())
item_stub = library_client.Item(my_stub_config)
item_id = item_stub.create(create_spec=item_model, client_token=client_token)

# 2 - Create an update session.
update_session_model = item_client.UpdateSessionModel()
update_session_model.library_item_id = item_id
client_token = str(uuid.uuid4())
update_session_stub = update_session_client.UpdateSession(my_stub_config)
session_id = update_session_stub.create(create_spec=update_session_model, client_token=client_token)

try :
# 3 - Create a file spec for the OVF envelope file.
file_spec = update_session_client.AddSpec()
file_spec.name = “ubuntu.ovf”
file_spec.source_type = update_session_client.File.SourceType.PUSH

# 4 - Link the OVF file spec to the update session.
update_file_stub = update_session_client.File(my_stub_config)
file_info = update_file_stub.File.add(update_session_id=session_id, file_spec=file_spec)
upload_uri = file_info.upload_endpoint.uri

# 5 - Use HTTP library to push the file, out of band.
file_name = “/medias/vms/ubuntu.ovf”
host = urlparse.urlsplit(upload_uri)
connection = httplib.HTTPConnection(host.netloc)
with open(file_name, “rb”) as f :
connection.request(“PUT”, upload_uri, f)

# 6 - Create a file spec for the VMDK file.
file_spec = update_session_client.AddSpec()
file_spec.name = “ubuntu_disk.vmdk”
file_spec.source_type = File.SourceType.PUSH

# 7 - Add the VMDK file spec to the update session.
file_info = update_file_stub.File.add(update_session_id=session_id, file_spec=file_spec)
upload_uri = file_info.upload_endpoint().uri

# 8 - Use HTTP library to push the file.
file_name = “/medias/storage/ubuntu_disk.vmdk”
host = urlparse.urlsplit(upload_uri)
connection = httplib.HTTPConnection(host.netloc)
with open(file_name, “rb”) as f :
connection.request(“PUT”, upload_uri, f)

# 9 - Commit the updates.
update_session_stub.complete(session_id)

finally :
# 10 - Delete the session.
update_session_stub.delete(session_id)
```

Upload an OVF or OVA Package from a Local File System to a Library Item Was this page helpful?

Last Updated May 12, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.

Other Product Support Resources Support [Support Portal](https://support.broadcom.com) [Product Communities](https://community.broadcom.com) [Knowledge Base](https://www.broadcom.com/support/knowledgebase) Learning [Brocade Education](https://www.broadcom.com/support/education/brocade) [Mainframe Software Education](https://www.broadcom.com/support/education/mainframe/education-program) [Software Education](https://www.broadcom.com/support/education/software) [VMware Learning](https://www.broadcom.com/support/education/vmware) Need more help? [Virtual Agent](https://support.broadcom.com) [Advanced Support](https://www.broadcom.com/support/services-support/ca-support/support-programs) [Contact Us](https://support.broadcom.com/web/ecx/contact-support) Was this page helpful?

Last Updated May 12, 2026

Feedback and Comments **

## Thank You!

Thank you for your interest in Broadcom. Your submission has been received.
