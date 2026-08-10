---
title: "Configuring GFS2 file systems Red Hat Enterprise Linux 9 | Red Hat Customer Portal"
type: reference
domain: rhel
slug: web-access-redhat-com-index-53
tier: reference
source: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_gfs2_file_systems/index
family: web-access-redhat-com
documentKind: "Web"
abstract: "Red Hat Customer Portal - Access to 24x7 support and knowledge 3.2. Mounting a GFS2 file system Before you can mount a GFS2 file system, the file system must exist, the volume where the file system exists must be activated, and the supporting clustering and locking systems must b"
---

# Configuring GFS2 file systems Red Hat Enterprise Linux 9 | Red Hat Customer Portal

> **Upstream / community source — not a vendor support statement.**
> Harvested from https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_gfs2_file_systems/index (capture: 2024-06-14, via wayback).
> Cite as `web:https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_gfs2_file_systems/index (RHEL 9 documentation (html-single), fetched 2024-06-14)`. Prefer a vendor/RH ground-truth source for
> support questions and note any difference.

Red Hat Customer Portal - Access to 24x7 support and knowledge

## 3.2. Mounting a GFS2 file system

Before you can mount a GFS2 file system, the file system must exist, the volume where the file system exists must be activated, and the supporting clustering and locking systems must be started. After those requirements have been met, you can mount the GFS2 file system as you would any Linux file system.

Note

You should always use Pacemaker to manage the GFS2 file system in a production environment rather than manually mounting the file system with a `mount` command, as this may cause issues at system shutdown.

To manipulate file ACLs, you must mount the file system with the `-o acl` mount option. If a file system is mounted without the `-o acl` mount option, users are allowed to view ACLs (with `getfacl`), but are not allowed to set them (with `setfacl`).

### 3.2.1. Mounting a GFS2 file system with no options specified

In this example, the GFS2 file system on `/dev/vg01/lvol0` is mounted on the `/mygfs2` directory.

```
# **mount /dev/vg01/lvol0 /mygfs2**
```

### 3.2.2. Mounting a GFS2 file system that specifies mount options

The following is the format for the command to mount a GFS2 file system that specifies mount options.

```
mount *BlockDevice* *MountPoint* -o *option*
```

`BlockDevice` Specifies the block device where the GFS2 file system resides. `MountPoint` Specifies the directory where the GFS2 file system should be mounted.

The `-o option` argument consists of GFS2-specific options or acceptable standard Linux `mount -o` options, or a combination of both. Multiple `option` parameters are separated by a comma and no spaces.

Note

The `mount` command is a Linux system command. In addition to using these GFS2-specific options, you can use other, standard, `mount` command options (for example, `-r`). For information about other Linux `mount` command options, see the Linux `mount` man page.

The following table describes the available GFS2-specific `-o option` values that can be passed to GFS2 at mount time.

Note

This table includes descriptions of options that are used with local file systems only. Note, however, that Red Hat does not support the use of GFS2 as a single-node file system. Red Hat will continue to support single-node GFS2 file systems for mounting snapshots of cluster file systems (for example, for backup purposes).

**Table 3.2. GFS2-Specific Mount Options**

| Option | Description
|

`acl`

|

Allows manipulating file ACLs. If a file system is mounted without the `acl` mount option, users are allowed to view ACLs (with `getfacl`), but are not allowed to set them (with `setfacl`).

|

`data=[ordered|writeback]`

|

When `data=ordered` is set, the user data modified by a transaction is flushed to the disk before the transaction is committed to disk. This should prevent the user from seeing uninitialized blocks in a file after a crash. When `data=writeback` mode is set, the user data is written to the disk at any time after it is dirtied; this does not provide the same consistency guarantee as `ordered` mode, but it should be slightly faster for some workloads. The default value is `ordered` mode.

|

`ignore_local_fs`

`Caution:` This option should not be used when GFS2 file systems are shared.

|

Forces GFS2 to treat the file system as a multi-host file system. By default, using `lock_nolock` automatically turns on the `localflocks` flag.

|

`localflocks`

`Caution:` This option should not be used when GFS2 file systems are shared.

|

Tells GFS2 to let the VFS (virtual file system) layer do all flock and fcntl. The `localflocks` flag is automatically turned on by `lock_nolock`.

|

`lockproto=``LockModuleName`

|

Allows the user to specify which locking protocol to use with the file system. If `LockModuleName` is not specified, the locking protocol name is read from the file system superblock.

|

`locktable=``LockTableName`

|

Allows the user to specify which locking table to use with the file system.

|

`quota=[off/account/on]`

|

Turns quotas on or off for a file system. Setting the quotas to be in the `account` state causes the per UID/GID usage statistics to be correctly maintained by the file system; limit and warn values are ignored. The default value is `off`.

|

`errors=panic|withdraw`

|

When `errors=panic` is specified, file system errors will cause a kernel panic. When `errors=withdraw` is specified, which is the default behavior, file system errors will cause the system to withdraw from the file system and make it inaccessible until the next reboot; in some cases the system may remain running.

|

`discard/nodiscard`

|

Causes GFS2 to generate "discard" I/O requests for blocks that have been freed. These can be used by suitable hardware to implement thin provisioning and similar schemes.

|

`barrier/nobarrier`

|

Causes GFS2 to send I/O barriers when flushing the journal. The default value is `on`. This option is automatically turned `off` if the underlying device does not support I/O barriers. Use of I/O barriers with GFS2 is highly recommended at all times unless the block device is designed so that it cannot lose its write cache content (for example, if it is on a UPS or it does not have a write cache).

|

`quota_quantum=*secs*`

|

Sets the number of seconds for which a change in the quota information may sit on one node before being written to the quota file. This is the preferred way to set this parameter. The value is an integer number of seconds greater than zero. The default is 60 seconds. Shorter settings result in faster updates of the lazy quota information and less likelihood of someone exceeding their quota. Longer settings make file system operations involving quotas faster and more efficient.

|

`statfs_quantum=*secs*`

|

Setting `statfs_quantum` to 0 is the preferred way to set the slow version of `statfs`. The default value is 30 secs which sets the maximum time period before `statfs` changes will be synced to the master `statfs` file. This can be adjusted to allow for faster, less accurate `statfs` values or slower more accurate values. When this option is set to 0, `statfs` will always report the true values.

|

`statfs_percent=*value*`

|

Provides a bound on the maximum percentage change in the `statfs` information about a local basis before it is synced back to the master `statfs` file, even if the time period has not expired. If the setting of `statfs_quantum` is 0, then this setting is ignored.

### 3.2.3. Unmounting a GFS2 file system

GFS2 file systems that have been mounted manually rather than automatically through Pacemaker will not be known to the system when file systems are unmounted at system shutdown. As a result, the GFS2 resource agent will not unmount the GFS2 file system. After the GFS2 resource agent is shut down, the standard shutdown process kills off all remaining user processes, including the cluster infrastructure, and tries to unmount the file system. This unmount will fail without the cluster infrastructure and the system will hang.

To prevent the system from hanging when the GFS2 file systems are unmounted, you should do one of the following:

- Always use Pacemaker to manage the GFS2 file system.
- If a GFS2 file system has been mounted manually with the `mount` command, be sure to unmount the file system manually with the `umount` command before rebooting or shutting down the system.

If your file system hangs while it is being unmounted during system shutdown under these circumstances, perform a hardware reboot. It is unlikely that any data will be lost since the file system is synced earlier in the shutdown process.

The GFS2 file system can be unmounted the same way as any Linux file system, by using the `umount` command.

Note

The `umount` command is a Linux system command. Information about this command can be found in the Linux `umount` command man pages.

Usage

```
umount *MountPoint*
```

`MountPoint` Specifies the directory where the GFS2 file system is currently mounted.

## 3.3. Backing up a GFS2 file system

It is important to make regular backups of your GFS2 file system in case of emergency, regardless of the size of your file system. Many system administrators feel safe because they are protected by RAID, multipath, mirroring, snapshots, and other forms of redundancy, but there is no such thing as safe enough.

It can be a problem to create a backup since the process of backing up a node or set of nodes usually involves reading the entire file system in sequence. If this is done from a single node, that node will retain all the information in cache until other nodes in the cluster start requesting locks. Running this type of backup program while the cluster is in operation will negatively impact performance.

Dropping the caches once the backup is complete reduces the time required by other nodes to regain ownership of their cluster locks and caches. This is still not ideal, however, because the other nodes will have stopped caching the data that they were caching before the backup process began. You can drop caches using the following command after the backup is complete:

```
echo -n 3 > /proc/sys/vm/drop_caches
```

It is faster if each node in the cluster backs up its own files so that the task is split between the nodes. You might be able to accomplish this with a script that uses the `rsync` command on node-specific directories.

Red Hat recommends making a GFS2 backup by creating a hardware snapshot on the SAN, presenting the snapshot to another system, and backing it up there. The backup system should mount the snapshot with `-o lockproto=lock_nolock` since it will not be in a cluster. Note, however, that Red Hat does not support the use of GFS2 as a single-node file system in a production environment. This option should be used only for the purposes of backup or for a secondary-site Disaster Recovery node, as described in [Minimum cluster size](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html-single/configuring_gfs2_file_systems/index#minimum_cluster_size). When using this option, you must ensure that the GFS2 file system is being used by only one system at a time.

## 3.4. Suspending activity on a GFS2 file system

You can suspend write activity to a file system by using the `dmsetup suspend` command. Suspending write activity allows hardware-based device snapshots to be used to capture the file system in a consistent state. The `dmsetup resume` command ends the suspension.

The format for the command to suspend activity on a GFS2 file system is as follows.

```
dmsetup suspend *MountPoint*
```

This example suspends writes to file system `/mygfs2`.

```
# **dmsetup suspend /mygfs2**
```

The format for the command to end suspension of activity on a GFS2 file system is as follows.

```
dmsetup resume *MountPoint*
```

This example ends suspension of writes to file system `/mygfs2`.

```
# **dmsetup resume /mygfs2**
```

## 3.5. Growing a GFS2 file system

The `gfs2_grow` command is used to expand a GFS2 file system after the device where the file system resides has been expanded. Running the `gfs2_grow` command on an existing GFS2 file system fills all spare space between the current end of the file system and the end of the device with a newly initialized GFS2 file system extension. All nodes in the cluster can then use the extra storage space that has been added.

Note

You cannot decrease the size of a GFS2 file system.

The `gfs2_grow` command must be run on a mounted file system. The following procedure increases the size of the GFS2 file system in a cluster that is mounted on the logical volume `shared_vg/shared_lv1` with a mount point of `/mnt/gfs2`.

**Procedure**

1. Perform a backup of the data on the file system.
2.

If you do not know the logical volume that is used by the file system to be expanded, you can determine this by running the `df *mountpoint*` command. This will display the device name in the following format:

`/dev/mapper/*vg*-*lv*`

For example, the device name `/dev/mapper/shared_vg-shared_lv1` indicates that the logical volume is `shared_vg/shared_lv1`.

3.

On one node of the cluster, expand the underlying cluster volume with the `lvextend` command.

```
# **lvextend -L+1G shared_vg/shared_lv1**
Size of logical volume shared_vg/shared_lv1 changed from 5.00 GiB (1280 extents) to 6.00 GiB (1536 extents).
WARNING: extending LV with a shared lock, other hosts may require LV refresh.
Logical volume shared_vg/shared_lv1 successfully resized.
```

4.

One one node of the cluster, increase the size of the GFS2 file system. Do not extend the file system if the logical volume was not refreshed on all of the nodes, otherwise the file system data may become unavailable throughout the cluster.

```
# **gfs2_grow /mnt/gfs2**
FS: Mount point: /mnt/gfs2
FS: Device: /dev/mapper/shared_vg-shared_lv1
FS: Size: 1310719 (0x13ffff)
DEV: Length: 1572864 (0x180000)
The file system will grow by 1024MB.
gfs2_grow complete.
```

5.

Run the `df` command on all nodes to check that the new space is now available in the file system. Note that it may take up to 30 seconds for the `df` command on all nodes to show the same file system size

```
# **df -h /mnt/gfs2**]
Filesystem Size Used Avail Use% Mounted on
/dev/mapper/shared_vg-shared_lv1 6.0G 4.5G 1.6G 75% /mnt/gfs2
```

## 3.6. Adding journals to a GFS2 file system

GFS2 requires one journal for each node in a cluster that needs to mount the file system. If you add additional nodes to the cluster, you can add journals to a GFS2 file system with the `gfs2_jadd` command. You can add journals to a GFS2 file system dynamically at any point without expanding the underlying logical volume. The `gfs2_jadd` command must be run on a mounted file system, but it needs to be run on only one node in the cluster. All the other nodes sense that the expansion has occurred.

Note

If a GFS2 file system is full, the `gfs2_jadd` command will fail, even if the logical volume containing the file system has been extended and is larger than the file system. This is because in a GFS2 file system, journals are plain files rather than embedded metadata, so simply extending the underlying logical volume will not provide space for the journals.

Before adding journals to a GFS2 file system, you can find out how many journals the GFS2 file system currently contains with the `gfs2_edit -p jindex` command, as in the following example:

```
# **gfs2_edit -p jindex /dev/sasdrives/scratch|grep journal**
3/3 [fc7745eb] 4/25 (0x4/0x19): File journal0
4/4 [8b70757d] 5/32859 (0x5/0x805b): File journal1
5/5 [127924c7] 6/65701 (0x6/0x100a5): File journal2
```

The format for the basic command to add journals to a GFS2 file system is as follows.

```
gfs2_jadd -j *Number* *MountPoint*
```

`Number` Specifies the number of new journals to be added. `MountPoint` Specifies the directory where the GFS2 file system is mounted.

In this example, one journal is added to the file system on the `/mygfs2` directory.

```
# **gfs2_jadd -j 1 /mygfs2**
```

# Chapter 4. GFS2 quota management

File system quotas are used to limit the amount of file system space a user or group can use. A user or group does not have a quota limit until one is set. When a GFS2 file system is mounted with the `quota=on` or `quota=account` option, GFS2 keeps track of the space used by each user and group even when there are no limits in place. GFS2 updates quota information in a transactional way so system crashes do not require quota usages to be reconstructed. To prevent a performance slowdown, a GFS2 node synchronizes updates to the quota file only periodically. The fuzzy quota accounting can allow users or groups to slightly exceed the set limit. To minimize this, GFS2 dynamically reduces the synchronization period as a hard quota limit is approached.

Note

GFS2 supports the standard Linux quota facilities. In order to use this you will need to install the **quota** RPM. This is the preferred way to administer quotas on GFS2 and should be used for all new deployments of GFS2 using quotas.

For more information about disk quotas, see the `man` pages of the following commands:

- `quotacheck`
- `edquota`
- `repquota`
- `quota`

## 4.1. Configuring GFS2 disk quotas

To implement disk quotas for GFS2 file systems, there are three steps to perform.

The steps to perform to implement disk quotas are as follows:

1. Set up quotas in enforcement or accounting mode.
2. Initialize the quota database file with current block usage information.
3. Assign quota policies. (In accounting mode, these policies are not enforced.)

Each of these steps is discussed in detail in the following sections.

### 4.1.1. Setting up quotas in enforcement or accounting mode

In GFS2 file systems, quotas are disabled by default. To enable quotas for a file system, mount the file system with the `quota=on` option specified.

To mount a file system with quotas enabled, specify `quota=on` for the `options` argument when creating the GFS2 file system resource in a cluster. For example, the following command specifies that the GFS2 `Filesystem` resource being created will be mounted with quotas enabled.

```
# **pcs resource create gfs2mount Filesystem options="quota=on" device=BLOCKDEVICE directory=MOUNTPOINT fstype=gfs2 clone**
```

It is possible to keep track of disk usage and maintain quota accounting for every user and group without enforcing the limit and warn values. To do this, mount the file system with the `quota=account` option specified.

To mount a file system with quotas disabled, specify `quota=off` for the `options` argument when creating the GFS2 file system resource in a cluster.

### 4.1.2. Creating the quota database files

After each quota-enabled file system is mounted, the system is capable of working with disk quotas. However, the file system itself is not yet ready to support quotas. The next step is to run the `quotacheck` command.

The `quotacheck` command examines quota-enabled file systems and builds a table of the current disk usage per file system. The table is then used to update the operating system’s copy of disk usage. In addition, the file system’s disk quota files are updated.

To create the quota files on the file system, use the `-u` and the `-g` options of the `quotacheck` command; both of these options must be specified for user and group quotas to be initialized. For example, if quotas are enabled for the `/home` file system, create the files in the `/home` directory:

```
# **quotacheck -ug /home**
```

### 4.1.3. Assigning quotas per user

The last step is assigning the disk quotas with the `edquota` command. Note that if you have mounted your file system in accounting mode (with the `quota=account` option specified), the quotas are not enforced.

To configure the quota for a user, as root in a shell prompt, execute the command:

```
# **edquota username**
```

Perform this step for each user who needs a quota. For example, if a quota is enabled for the `/home` partition (`/dev/VolGroup00/LogVol02` in the example below) and the command `edquota testuser` is executed, the following is shown in the editor configured as the default for the system:

```
Disk quotas for user testuser (uid 501):
Filesystem blocks soft hard inodes soft hard
/dev/VolGroup00/LogVol02 440436 0 0
```

Note

The text editor defined by the `EDITOR` environment variable is used by `edquota`. To change the editor, set the `EDITOR` environment variable in your `~/.bash_profile` file to the full path of the editor of your choice.

The first column is the name of the file system that has a quota enabled for it. The second column shows how many blocks the user is currently using. The next two columns are used to set soft and hard block limits for the user on the file system.

The soft block limit defines the maximum amount of disk space that can be used.

The hard block limit is the absolute maximum amount of disk space that a user or group can use. Once this limit is reached, no further disk space can be used.

The GFS2 file system does not maintain quotas for inodes, so these columns do not apply to GFS2 file systems and will be blank.

If any of the values are set to 0, that limit is not set. In the text editor, change the limits. For example:

```
Disk quotas for user testuser (uid 501):
Filesystem blocks soft hard inodes soft hard
/dev/VolGroup00/LogVol02 440436 500000 550000
```

To verify that the quota for the user has been set, use the following command:

```
# **quota testuser**
```

You can also set quotas from the command line with the `setquota` command. For information about the `setquota` command, see the `setquota`(8) man page.

### 4.1.4. Assigning quotas per group

Quotas can also be assigned on a per-group basis. Note that if you have mounted your file system in accounting mode (with the `account=on` option specified), the quotas are not enforced.

To set a group quota for the `devel` group (the group must exist prior to setting the group quota), use the following command:

```
# **edquota -g devel**
```

This command displays the existing quota for the group in the text editor:

```
Disk quotas for group devel (gid 505):
Filesystem blocks soft hard inodes soft hard
/dev/VolGroup00/LogVol02 440400 0 0
```

The GFS2 file system does not maintain quotas for inodes, so these columns do not apply to GFS2 file systems and will be blank. Modify the limits, then save the file.

To verify that the group quota has been set, use the following command:

```
$ **quota -g devel**
```

## 4.2. Managing GFS2 disk Quotas

If quotas are implemented, they need some maintenance, mostly in the form of watching to see if the quotas are exceeded and making sure the quotas are accurate.

If users repeatedly exceed their quotas or consistently reach their soft limits, a system administrator has a few choices to make depending on what type of users they are and how much disk space impacts their work. The administrator can either help the user determine how to use less disk space or increase the user’s disk quota.

You can create a disk usage report by running the `repquota` utility. For example, the command `repquota /home` produces this output:

```
*** Report for user quotas on device /dev/mapper/VolGroup00-LogVol02
Block grace time: 7days; Inode grace time: 7days
Block limits File limits
User used soft hard grace used soft hard grace
----------------------------------------------------------------------
root -- 36 0 0 4 0 0
kristin -- 540 0 0 125 0 0
testuser -- 440400 500000 550000 37418 0 0
```

To view the disk usage report for all (option `-a`) quota-enabled file systems, use the command:

```
# **repquota -a**
```

The `--` displayed after each user is a quick way to determine whether the block limits have been exceeded. If the block soft limit is exceeded, a `+` appears in place of the first `-` in the output. The second `-` indicates the inode limit, but GFS2 file systems do not support inode limits so that character will remain as `-`. GFS2 file systems do not support a grace period, so the `grace` column will remain blank.

Note that the `repquota` command is not supported over NFS, irrespective of the underlying file system.

## 4.3. Keeping GFS2 disk quotas accurate with the quotacheck command

If you enable quotas on your file system after a period of time when you have been running with quotas disabled, you should run the `quotacheck` command to create, check, and repair quota files. Additionally, you may want to run the `quotacheck` command if you think your quota files may not be accurate, as may occur when a file system is not unmounted cleanly after a system crash.

For more information about the `quotacheck` command, see the `quotacheck(8)` man page.

Note

Run `quotacheck` when the file system is relatively idle on all nodes because disk activity may affect the computed quota values.

## 4.4. Synchronizing quotas with the quotasync Command

GFS2 stores all quota information in its own internal file on disk. A GFS2 node does not update this quota file for every file system write; rather, by default it updates the quota file once every 60 seconds. This is necessary to avoid contention among nodes writing to the quota file, which would cause a slowdown in performance.

As a user or group approaches their quota limit, GFS2 dynamically reduces the time between its quota-file updates to prevent the limit from being exceeded. The normal time period between quota synchronizations is a tunable parameter, `quota_quantum`. You can change this from its default value of 60 seconds using the `quota_quantum=` mount option, as described in the "GFS2-Specific Mount Options" table in [Mounting a GFS2 file system that specifies mount options](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/assembly_creating-mounting-gfs2-configuring-gfs2-file-systems#mounting_a_gfs2_file_system_that_specifies_mount_options).

The `quota_quantum` parameter must be set on each node and each time the file system is mounted. Changes to the `quota_quantum` parameter are not persistent across unmounts. You can update the `quota_quantum` value with the `mount -o remount`.

You can use the `quotasync` command to synchronize the quota information from a node to the on-disk quota file between the automatic updates performed by GFS2. Usage **Synchronizing Quota Information**

```
quotasync [-ug] -a|*mountpoint*...
```

`u` Sync the user quota files. `g` Sync the group quota files `a` Sync all file systems that are currently quota-enabled and support sync. When -a is absent, a file system mountpoint should be specified. `mountpoint` Specifies the GFS2 file system to which the actions apply.

You can tune the time between synchronizations by specifying a `quota-quantum` mount option.

```
# **mount -o quota_quantum=*secs*,remount *BlockDevice* *MountPoint***
```

`MountPoint` Specifies the GFS2 file system to which the actions apply. `secs` Specifies the new time period between regular quota-file synchronizations by GFS2. Smaller values may increase contention and slow down performance.

The following example synchronizes all the cached dirty quotas from the node it is run on to the on-disk quota file for the file system `/mnt/mygfs2`.

```
# **quotasync -ug /mnt/mygfs2**
```

This following example changes the default time period between regular quota-file updates to one hour (3600 seconds) for file system `/mnt/mygfs2` when remounting that file system on logical volume `/dev/volgroup/logical_volume`.

```
# **mount -o quota_quantum=3600,remount /dev/volgroup/logical_volume /mnt/mygfs2**
```

# Chapter 5. GFS2 file system repair

When nodes fail with the file system mounted, file system journaling allows fast recovery. However, if a storage device loses power or is physically disconnected, file system corruption may occur. (Journaling cannot be used to recover from storage subsystem failures.) When that type of corruption occurs, you can recover the GFS2 file system by using the `fsck.gfs2` command.

Important

The `fsck.gfs2` command must be run only on a file system that is unmounted from all nodes. When the file system is being managed as a Pacemaker cluster resource, you can disable the file system resource, which unmounts the file system. After running the `fsck.gfs2` command, you enable the file system resource again. The *timeout* value specified with the `--wait` option of the `pcs resource disable` indicates a value in seconds.

```
pcs resource disable --wait=*timeoutvalue* *resource_id*
[fsck.gfs2]
pcs resource enable *resource_id*
```

Note that even if a file system is part of a resource group, as in an encrypted file system deployment, you need to disable only the file system resource in order to run the fsck command on the file system. You must not disable the entire resource group.

To ensure that `fsck.gfs2` command does not run on a GFS2 file system at boot time, you can set the `run_fsck` parameter of the `options` argument when creating the GFS2 file system resource in a cluster. Specifying `"run_fsck=no"` will indicate that you should not run the `fsck` command.

## 5.1. Determining required memory for running fsck.gfs2

Running the `fsck.gfs2` command may require system memory above and beyond the memory used for the operating system and kernel. Larger file systems in particular may require additional memory to run this command.

The following table shows approximate values of memory that may be required to run `fsck.gfs2` file systems on GFS2 file systems that are 1TB, 10TB, and 100TB in size with a block size of 4K.

| GFS2 file system size | Approximate memory required to run `fsck.gfs2`
|

1 TB

|

0.16 GB

|

10 TB

|

1.6 GB

|

100 TB

|

16 GB

Note that a smaller block size for the file system would require a larger amount of memory. For example, GFS2 file systems with a block size of 1K would require four times the amount of memory indicated in this table.

## 5.2. Repairing a gfs2 filesystem

The format of the `fsck.gfs2` command to repair a GFS2 filesystem is as follows:

```
fsck.gfs2 -y *BlockDevice*
```

`-y` The `-y` flag causes all questions to be answered with `yes`. With the `-y` flag specified, the `fsck.gfs2` command does not prompt you for an answer before making changes. `BlockDevice` Specifies the block device where the GFS2 file system resides.

In this example, the GFS2 file system residing on block device `/dev/testvg/testlv` is repaired. All queries to repair are automatically answered with `yes`.

```
# **fsck.gfs2 -y /dev/testvg/testlv**
Initializing fsck
Validating Resource Group index.
Level 1 RG check.
(level 1 passed)
Clearing journals (this may take a while)...
Journals cleared.
Starting pass1
Pass1 complete
Starting pass1b
Pass1b complete
Starting pass1c
Pass1c complete
Starting pass2
Pass2 complete
Starting pass3
Pass3 complete
Starting pass4
Pass4 complete
Starting pass5
Pass5 complete
Writing changes to disk
fsck.gfs2 complete
```

# Chapter 6. Improving GFS2 performance

There are many aspects of GFS2 configuration that you can analyze to improve file system performance.

For general recommendations for deploying and upgrading Red Hat Enterprise Linux clusters using the High Availability Add-On and Red Hat Global File System 2 (GFS2) see the article [Red Hat Enterprise Linux Cluster, High Availability, and GFS Deployment Best Practices](https://access.redhat.com/kb/docs/DOC-40821) on the Red Hat Customer Portal.

## 6.1. GFS2 file system defragmentation

While there is no defragmentation tool for GFS2 on Red Hat Enterprise Linux, you can defragment individual files by identifying them with the `filefrag` tool, copying them to temporary files, and renaming the temporary files to replace the originals.

## 6.2. GFS2 node locking

In order to get the best performance from a GFS2 file system, it is important to understand some of the basic theory of its operation. A single node file system is implemented alongside a cache, the purpose of which is to eliminate latency of disk accesses when using frequently requested data. In Linux the page cache (and historically the buffer cache) provide this caching function.

With GFS2, each node has its own page cache which may contain some portion of the on-disk data. GFS2 uses a locking mechanism called *glocks* (pronounced gee-locks) to maintain the integrity of the cache between nodes. The glock subsystem provides a cache management function which is implemented using the *distributed lock manager* (DLM) as the underlying communication layer.

The glocks provide protection for the cache on a per-inode basis, so there is one lock per inode which is used for controlling the caching layer. If that glock is granted in shared mode (DLM lock mode: PR) then the data under that glock may be cached upon one or more nodes at the same time, so that all the nodes may have local access to the data.

If the glock is granted in exclusive mode (DLM lock mode: EX) then only a single node may cache the data under that glock. This mode is used by all operations which modify the data (such as the `write` system call).

If another node requests a glock which cannot be granted immediately, then the DLM sends a message to the node or nodes which currently hold the glocks blocking the new request to ask them to drop their locks. Dropping glocks can be (by the standards of most file system operations) a long process. Dropping a shared glock requires only that the cache be invalidated, which is relatively quick and proportional to the amount of cached data.

Dropping an exclusive glock requires a log flush, and writing back any changed data to disk, followed by the invalidation as per the shared glock.

The difference between a single node file system and GFS2, then, is that a single node file system has a single cache and GFS2 has a separate cache on each node. In both cases, latency to access cached data is of a similar order of magnitude, but the latency to access uncached data is much greater in GFS2 if another node has previously cached that same data.

Operations such as `read` (buffered), `stat,` and `readdir` only require a shared glock. Operations such as `write` (buffered), `mkdir`, `rmdir`, and `unlink` require an exclusive glock. Direct I/O read/write operations require a deferred glock if no allocation is taking place, or an exclusive glock if the write requires an allocation (that is, extending the file, or hole filling).

There are two main performance considerations which follow from this. First, read-only operations parallelize extremely well across a cluster, since they can run independently on every node. Second, operations requiring an exclusive glock can reduce performance, if there are multiple nodes contending for access to the same inode(s). Consideration of the working set on each node is thus an important factor in GFS2 file system performance such as when, for example, you perform a file system backup, as described in [Backing up a GFS2 file system](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/assembly_creating-mounting-gfs2-configuring-gfs2-file-systems#proc_backing-up-a-gfs2-filesystem-creating-mounting-gfs2).

A further consequence of this is that we recommend the use of the `noatime` or `nodiratime` mount option with GFS2 whenever possible, with the preference for `noatime` where the application allows for this. This prevents reads from requiring exclusive locks to update the `atime` timestamp.

For users who are concerned about the working set or caching efficiency, GFS2 provides tools that allow you to monitor the performance of a GFS2 file system: Performance Co-Pilot and GFS2 tracepoints.

Note

Due to the way in which GFS2’s caching is implemented the best performance is obtained when either of the following takes place:

- An inode is used in a read-only fashion across all nodes.
- An inode is written or modified from a single node only.

Note that inserting and removing entries from a directory during file creation and deletion counts as writing to the directory inode.

It is possible to break this rule provided that it is broken relatively infrequently. Ignoring this rule too often will result in a severe performance penalty.

If you `mmap`() a file on GFS2 with a read/write mapping, but only read from it, this only counts as a read.

If you do not set the `noatime` `mount` parameter, then reads will also result in writes to update the file timestamps. We recommend that all GFS2 users should mount with `noatime` unless they have a specific requirement for `atime`.

## 6.3. Issues with Posix locking

When using Posix locking, you should take the following into account:

- Use of Flocks will yield faster processing than use of Posix locks.
- Programs using Posix locks in GFS2 should avoid using the `GETLK` function since, in a clustered environment, the process ID may be for a different node in the cluster.

## 6.4. Performance tuning with GFS2

It is usually possible to alter the way in which a troublesome application stores its data in order to gain a considerable performance advantage.

A typical example of a troublesome application is an email server. These are often laid out with a spool directory containing files for each user (`mbox`), or with a directory for each user containing a file for each message (`maildir`). When requests arrive over IMAP, the ideal arrangement is to give each user an affinity to a particular node. That way their requests to view and delete email messages will tend to be served from the cache on that one node. Obviously if that node fails, then the session can be restarted on a different node.

When mail arrives by means of SMTP, then again the individual nodes can be set up so as to pass a certain user’s mail to a particular node by default. If the default node is not up, then the message can be saved directly into the user’s mail spool by the receiving node. Again this design is intended to keep particular sets of files cached on just one node in the normal case, but to allow direct access in the case of node failure.

This setup allows the best use of GFS2’s page cache and also makes failures transparent to the application, whether `imap` or `smtp`.

Backup is often another tricky area. Again, if it is possible it is greatly preferable to back up the working set of each node directly from the node which is caching that particular set of inodes. If you have a backup script which runs at a regular point in time, and that seems to coincide with a spike in the response time of an application running on GFS2, then there is a good chance that the cluster may not be making the most efficient use of the page cache.

Obviously, if you are in the position of being able to stop the application in order to perform a backup, then this will not be a problem. On the other hand, if a backup is run from just one node, then after it has completed a large portion of the file system will be cached on that node, with a performance penalty for subsequent accesses from other nodes. This can be mitigated to a certain extent by dropping the VFS page cache on the backup node after the backup has completed with following command:

```
echo -n 3 >/proc/sys/vm/drop_caches
```

However this is not as good a solution as taking care to ensure the working set on each node is either shared, mostly read-only across the cluster, or accessed largely from a single node.

## 6.5. Troubleshooting GFS2 performance with the GFS2 lock dump

If your cluster performance is suffering because of inefficient use of GFS2 caching, you may see large and increasing I/O wait times. You can make use of GFS2’s lock dump information to determine the cause of the problem.

The GFS2 lock dump information can be gathered from the `debugfs` file which can be found at the following path name, assuming that `debugfs` is mounted on `/sys/kernel/debug/`:

```
/sys/kernel/debug/gfs2/*fsname*/glocks
```

The content of the file is a series of lines. Each line starting with G: represents one glock, and the following lines, indented by a single space, represent an item of information relating to the glock immediately before them in the file.

The best way to use the `debugfs` file is to use the `cat` command to take a copy of the complete content of the file (it might take a long time if you have a large amount of RAM and a lot of cached inodes) while the application is experiencing problems, and then looking through the resulting data at a later date.

Note

It can be useful to make two copies of the `debugfs` file, one a few seconds or even a minute or two after the other. By comparing the holder information in the two traces relating to the same glock number, you can tell whether the workload is making progress (it is just slow) or whether it has become stuck (which is always a bug and should be reported to Red Hat support immediately).

Lines in the `debugfs` file starting with H: (holders) represent lock requests either granted or waiting to be granted. The flags field on the holders line f: shows which: The 'W' flag refers to a waiting request, the 'H' flag refers to a granted request. The glocks which have large numbers of waiting requests are likely to be those which are experiencing particular contention.

The following tables show the meanings of the glock flags and glock holder flags.

**Table 6.1. Glock flags**

| Flag | Name | Meaning
|

b

|

Blocking

|

Valid when the locked flag is set, and indicates that the operation that has been requested from the DLM may block. This flag is cleared for demotion operations and for "try" locks. The purpose of this flag is to allow gathering of stats of the DLM response time independent from the time taken by other nodes to demote locks.

|

d

|

Pending demote

|

A deferred (remote) demote request

|

D

|

Demote

|

A demote request (local or remote)

|

f

|

Log flush

|

The log needs to be committed before releasing this glock

|

F

|

Frozen

|

Replies from remote nodes ignored - recovery is in progress. This flag is not related to file system freeze, which uses a different mechanism, but is used only in recovery.

|

i

|

Invalidate in progress

|

In the process of invalidating pages under this glock

|

I

|

Initial

|

Set when DLM lock is associated with this glock

|

l

|

Locked

|

The glock is in the process of changing state

|

L

|

LRU

|

Set when the glock is on the LRU list

|

o

|

Object

|

Set when the glock is associated with an object (that is, an inode for type 2 glocks, and a resource group for type 3 glocks)

|

p

|

Demote in progress

|

The glock is in the process of responding to a demote request

|

q

|

Queued

|

Set when a holder is queued to a glock, and cleared when the glock is held, but there are no remaining holders. Used as part of the algorithm the calculates the minimum hold time for a glock.

|

r

|

Reply pending

|

Reply received from remote node is awaiting processing

|

y

|

Dirty

|

Data needs flushing to disk before releasing this glock

**Table 6.2. Glock holder flags**

| Flag | Name | Meaning
|

a

|

Async

|

Do not wait for glock result (will poll for result later)

|

A

|

Any

|

Any compatible lock mode is acceptable

|

c

|

No cache

|

When unlocked, demote DLM lock immediately

|

e

|

No expire

|

Ignore subsequent lock cancel requests

|

E

|

exact

|

Must have exact lock mode

|

F

|

First

|

Set when holder is the first to be granted for this lock

|

H

|

Holder

|

Indicates that requested lock is granted

|

p

|

Priority

|

Enqueue holder at the head of the queue

|

t

|

Try

|

A "try" lock

|

T

|

Try 1CB

|

A "try" lock that sends a callback

|

W

|

Wait

|

Set while waiting for request to complete

Having identified a glock which is causing a problem, the next step is to find out which inode it relates to. The glock number (n: on the G: line) indicates this. It is of the form *type*/*number* and if *type* is 2, then the glock is an inode glock and the *number* is an inode number. To track down the inode, you can then run `find -inum *number*` where *number* is the inode number converted from the hex format in the glocks file into decimal.

Warning

If you run the `find` command on a file system when it is experiencing lock contention, you are likely to make the problem worse. It is a good idea to stop the application before running the `find` command when you are looking for contended inodes.

The following table shows the meanings of the different glock types.

**Table 6.3. Glock types**

| Type number | Lock type | Use
|

1

|

Trans

|

Transaction lock

|

2

|

Inode

|

Inode metadata and data

|

3

|

Rgrp

|

Resource group metadata

|

4

|

Meta

|

The superblock

|

5

|

Iopen

|

Inode last closer detection

|

6

|

Flock

|

`flock`(2) syscall

|

8

|

Quota

|

Quota operations

|

9

|

Journal

|

Journal mutex

If the glock that was identified was of a different type, then it is most likely to be of type 3: (resource group). If you see significant numbers of processes waiting for other types of glock under normal loads, report this to Red Hat support.

If you do see a number of waiting requests queued on a resource group lock there may be a number of reasons for this. One is that there are a large number of nodes compared to the number of resource groups in the file system. Another is that the file system may be very nearly full (requiring, on average, longer searches for free blocks). The situation in both cases can be improved by adding more storage and using the `gfs2_grow` command to expand the file system.

## 6.6. Enabling data journaling

Ordinarily, GFS2 writes only metadata to its journal. File contents are subsequently written to disk by the kernel’s periodic sync that flushes file system buffers. An `fsync()` call on a file causes the file’s data to be written to disk immediately. The call returns when the disk reports that all data is safely written.

Data journaling can result in a reduced `fsync()` time for very small files because the file data is written to the journal in addition to the metadata. This advantage rapidly reduces as the file size increases. Writing to medium and larger files will be much slower with data journaling turned on.

Applications that rely on `fsync()` to sync file data may see improved performance by using data journaling. Data journaling can be enabled automatically for any GFS2 files created in a flagged directory (and all its subdirectories). Existing files with zero length can also have data journaling turned on or off.

Enabling data journaling on a directory sets the directory to "inherit jdata", which indicates that all files and directories subsequently created in that directory are journaled. You can enable and disable data journaling on a file with the `chattr` command.

The following commands enable data journaling on the `/mnt/gfs2/gfs2_dir/newfile` file and then check whether the flag has been set properly.

```
# **chattr +j /mnt/gfs2/gfs2_dir/newfile**
# **lsattr /mnt/gfs2/gfs2_dir**
---------j--- /mnt/gfs2/gfs2_dir/newfile
```

The following commands disable data journaling on the `/mnt/gfs2/gfs2_dir/newfile` file and then check whether the flag has been set properly.

```
# **chattr -j /mnt/gfs2/gfs2_dir/newfile**
# **lsattr /mnt/gfs2/gfs2_dir**
------------- /mnt/gfs2/gfs2_dir/newfile
```

You can also use the `chattr` command to set the `j` flag on a directory. When you set this flag for a directory, all files and directories subsequently created in that directory are journaled. The following set of commands sets the `j` flag on the `gfs2_dir` directory, then checks whether the flag has been set properly. After this, the commands create a new file called `newfile` in the `/mnt/gfs2/gfs2_dir` directory and then check whether the `j` flag has been set for the file. Since the `j` flag is set for the directory, then `newfile` should also have journaling enabled.

```
# **chattr -j /mnt/gfs2/gfs2_dir**
# **lsattr /mnt/gfs2**
---------j--- /mnt/gfs2/gfs2_dir
# **touch /mnt/gfs2/gfs2_dir/newfile**
# **lsattr /mnt/gfs2/gfs2_dir**
---------j--- /mnt/gfs2/gfs2_dir/newfile
```

# Chapter 7. Diagnosing and correcting problems with GFS2 file systems

The following procedures describe some common GFS2 issues and provide information on how to address them.

## 7.1. GFS2 file system unavailable to a node (the GFS2 withdraw function)

The GFS2 *withdraw* function is a data integrity feature of the GFS2 file system that prevents potential file system damage due to faulty hardware or kernel software. If the GFS2 kernel module detects an inconsistency while using a GFS2 file system on any given cluster node, it withdraws from the file system, leaving it unavailable to that node until it is unmounted and remounted (or the machine detecting the problem is rebooted). All other mounted GFS2 file systems remain fully functional on that node. (The GFS2 withdraw function is less severe than a kernel panic, which causes the node to be fenced.)

The main categories of inconsistency that can cause a GFS2 withdraw are as follows:

- Inode consistency error
- Resource group consistency error
- Journal consistency error
- Magic number metadata consistency error
- Metadata type consistency error

An example of an inconsistency that would cause a GFS2 withdraw is an incorrect block count for a file’s inode. When GFS2 deletes a file, it systematically removes all the data and metadata blocks referenced by that file. When done, it checks the inode’s block count. If the block count is not 1 (meaning all that is left is the disk inode itself), that indicates a file system inconsistency, since the inode’s block count did not match the actual blocks used for the file. In many cases, the problem may have been caused by faulty hardware (faulty memory, motherboard, HBA, disk drives, cables, and so forth). It may also have been caused by a kernel bug (another kernel module accidentally overwriting GFS2’s memory), or actual file system damage (caused by a GFS2 bug).

In most cases, the best way to recover from a withdrawn GFS2 file system is to reboot or fence the node. The withdrawn GFS2 file system will give you an opportunity to relocate services to another node in the cluster. After services are relocated you can reboot the node or force a fence with this command.

```
pcs stonith fence *node*
```

Warning

Do not try to unmount and remount the file system manually with the `umount` and `mount` commands. You must use the `pcs` command, otherwise Pacemaker will detect the file system service has disappeared and fence the node.

The consistency problem that caused the withdraw may make stopping the file system service impossible as it may cause the system to hang.

If the problem persists after a remount, you should stop the file system service to unmount the file system from all nodes in the cluster, then perform a file system check with the `fsck.gfs2` command before restarting the service with the following procedure.

1. Reboot the affected node.
2.

Disable the non-clone file system service in Pacemaker to unmount the file system from every node in the cluster.

```
# **pcs resource disable --wait=100 mydata_fs**
```

3.

From one node of the cluster, run the `fsck.gfs2` command on the file system device to check for and repair any file system damage.

```
# **fsck.gfs2 -y /dev/vg_mydata/mydata > /tmp/fsck.out**
```

4.

Remount the GFS2 file system from all nodes by re-enabling the file system service:

```
# **pcs resource enable --wait=100 mydata_fs**
```

You can override the GFS2 withdraw function by mounting the file system with the `-o errors=panic` option specified in the file system service.

```
# **pcs resource update mydata_fs “options=noatime,errors=panic”**
```

When this option is specified, any errors that would normally cause the system to withdraw force a kernel panic instead. This stops the node’s communications, which causes the node to be fenced. This is especially useful for clusters that are left unattended for long periods of time without monitoring or intervention.

Internally, the GFS2 withdraw function works by disconnecting the locking protocol to ensure that all further file system operations result in I/O errors. As a result, when the withdraw occurs, it is normal to see a number of I/O errors from the device mapper device reported in the system logs.

## 7.2. GFS2 file system hangs and requires reboot of one node

If your GFS2 file system hangs and does not return commands run against it, but rebooting one specific node returns the system to normal, this may be indicative of a locking problem or bug. Should this occur, gather GFS2 data during one of these occurences and open a support ticket with Red Hat Support, as described in [Gathering GFS2 data for troubleshooting](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/assembly_troubleshooting-gfs2-configuring-gfs2-file-systems#proc_gathering-gfs2-data-troubleshooting-gfs2).

## 7.3. GFS2 file system hangs and requires reboot of all nodes

If your GFS2 file system hangs and does not return commands run against it, requiring that you reboot all nodes in the cluster before using it, check for the following issues.

- You may have had a failed fence. GFS2 file systems will freeze to ensure data integrity in the event of a failed fence. Check the messages logs to see if there are any failed fences at the time of the hang. Ensure that fencing is configured correctly.
-

The GFS2 file system may have withdrawn. Check through the messages logs for the word `withdraw` and check for any messages and call traces from GFS2 indicating that the file system has been withdrawn. A withdraw is indicative of file system corruption, a storage failure, or a bug. At the earliest time when it is convenient to unmount the file system, you should perform the following procedure:

1.

Reboot the node on which the withdraw occurred.

```
# **/sbin/reboot**
```

2.

Stop the file system resource to unmount the GFS2 file system on all nodes.

```
# **pcs resource disable --wait=100 mydata_fs**
```

3.

Capture the metadata with the `gfs2_edit savemeta…​` command. You should ensure that there is sufficient space for the file, which in some cases may be large. In this example, the metadata is saved to a file in the `/root` directory.

```
# **gfs2_edit savemeta /dev/vg_mydata/mydata /root/gfs2metadata.gz**
```

4.

Update the `gfs2-utils` package.

```
# **sudo dnf update gfs2-utils**
```

5.

On one node, run the `fsck.gfs2` command on the file system to ensure file system integrity and repair any damage.

```
# **fsck.gfs2 -y /dev/vg_mydata/mydata > /tmp/fsck.out**
```

6.

After the `fsck.gfs2` command has completed, re-enable the file system resource to return it to service:

```
# **pcs resource enable --wait=100 mydata_fs**
```

7.

Open a support ticket with Red Hat Support. Inform them you experienced a GFS2 withdraw and provide logs and the debugging information generated by the `sosreports` and `gfs2_edit savemeta` commands.

In some instances of a GFS2 withdraw, commands can hang that are trying to access the file system or its block device. In these cases a hard reboot is required to reboot the cluster.

For information about the GFS2 withdraw function, see [GFS2 filesystem unavailable to a node (the GFS2 withdraw function)](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/assembly_troubleshooting-gfs2-configuring-gfs2-file-systems#ref_gfs2-filesystem-unavailable-troubleshooting-gfs2).

- This error may be indicative of a locking problem or bug. Gather data during one of these occurrences and open a support ticket with Red Hat Support, as described in [Gathering GFS2 data for troubleshooting](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/assembly_troubleshooting-gfs2-configuring-gfs2-file-systems#proc_gathering-gfs2-data-troubleshooting-gfs2).

## 7.4. GFS2 file system does not mount on newly added cluster node

If you add a new node to a cluster and find that you cannot mount your GFS2 file system on that node, you may have fewer journals on the GFS2 file system than nodes attempting to access the GFS2 file system. You must have one journal per GFS2 host you intend to mount the file system on (with the exception of GFS2 file systems mounted with the `spectator` mount option set, since these do not require a journal). You can add journals to a GFS2 file system with the `gfs2_jadd` command, as described in [Adding journals to a GFS2 file system](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/assembly_creating-mounting-gfs2-configuring-gfs2-file-systems#proc_adding-gfs2-journal-creating-mounting-gfs2).

## 7.5. Space indicated as used in empty file system

If you have an empty GFS2 file system, the `df` command will show that there is space being taken up. This is because GFS2 file system journals consume space (number of journals * journal size) on disk. f you created a GFS2 file system with a large number of journals or specified a large journal size then you will be see (number of journals * journal size) as already in use when you execute the `df` command. Even if you did not specify a large number of journals or large journals, small GFS2 file systems (in the 1GB or less range) will show a large amount of space as being in use with the default GFS2 journal size.

## 7.6. Gathering GFS2 data for troubleshooting

If your GFS2 file system hangs and does not return commands run against it and you find that you need to open a ticket with Red Hat Support, you should first gather the following data:

-

The GFS2 lock dump for the file system on each node:

```
cat /sys/kernel/debug/gfs2/*fsname*/glocks >glocks.*fsname*.*nodename*
```

-

The DLM lock dump for the file system on each node: You can get this information with the `dlm_tool`:

```
dlm_tool lockdebug -sv *lsname*
```

In this command, *lsname* is the lockspace name used by DLM for the file system in question. You can find this value in the output from the `group_tool` command.

- The output from the `sysrq -t` command.
- The contents of the `/var/log/messages` file.

Once you have gathered that data, you can open a ticket with Red Hat Support and provide the data you have collected.

# Chapter 8. GFS2 file systems in a cluster

Use the following administrative procedures to configure GFS2 file systems in a Red Hat high availability cluster.

## 8.1. Configuring a GFS2 file system in a cluster

You can set up a Pacemaker cluster that includes GFS2 file systems with the following procedure. In this example, you create three GFS2 file systems on three logical volumes in a two-node cluster.

**Prerequisites**

- Install and start the cluster software on both cluster nodes and create a basic two-node cluster.
- Configure fencing for the cluster.

For information about creating a Pacemaker cluster and configuring fencing for the cluster, see [Creating a Red Hat High-Availability cluster with Pacemaker](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_high_availability_clusters/assembly_creating-high-availability-cluster-configuring-and-managing-high-availability-clusters).

**Procedure**

1.

On both nodes in the cluster, enable the repository for Resilient Storage that corresponds to your system architecture. For example, to enable the Resilient Storage repository for an x86_64 system, you can enter the following `subscription-manager` command:

```
# **subscription-manager repos --enable=rhel-9-for-x86_64-resilientstorage-rpms**
```

Note that the Resilient Storage repository is a superset of the High Availability repository. If you enable the Resilient Storage repository you do not also need to enable the High Availability repository.

2.

On both nodes of the cluster, install the `lvm2-lockd`, `gfs2-utils`, and `dlm` packages. To support these packages, you must be subscribed to the AppStream channel and the Resilient Storage channel.

```
# **dnf install lvm2-lockd gfs2-utils dlm**
```

3.

On both nodes of the cluster, set the `use_lvmlockd` configuration option in the `/etc/lvm/lvm.conf` file to `use_lvmlockd=1`.

```
...
use_lvmlockd = 1
...
```

4.

Set the global Pacemaker parameter `no-quorum-policy` to `freeze`.

Note

By default, the value of `no-quorum-policy` is set to `stop`, indicating that once quorum is lost, all the resources on the remaining partition will immediately be stopped. Typically this default is the safest and most optimal option, but unlike most resources, GFS2 requires quorum to function. When quorum is lost both the applications using the GFS2 mounts and the GFS2 mount itself cannot be correctly stopped. Any attempts to stop these resources without quorum will fail which will ultimately result in the entire cluster being fenced every time quorum is lost.

To address this situation, set `no-quorum-policy` to `freeze` when GFS2 is in use. This means that when quorum is lost, the remaining partition will do nothing until quorum is regained.

```
[root@z1 ~]# **pcs property set no-quorum-policy=freeze**
```

5.

Set up a `dlm` resource. This is a required dependency for configuring a GFS2 file system in a cluster. This example creates the `dlm` resource as part of a resource group named `locking`.

```
[root@z1 ~]# **pcs resource create dlm --group locking ocf:pacemaker:controld op monitor interval=30s on-fail=fence**
```

6.

Clone the `locking` resource group so that the resource group can be active on both nodes of the cluster.

```
[root@z1 ~]# **pcs resource clone locking interleave=true**
```

7.

Set up an `lvmlockd` resource as part of the `locking` resource group.

```
[root@z1 ~]# **pcs resource create lvmlockd --group locking ocf:heartbeat:lvmlockd op monitor interval=30s on-fail=fence**
```

8.

Check the status of the cluster to ensure that the `locking` resource group has started on both nodes of the cluster.

```
[root@z1 ~]# **pcs status --full**
Cluster name: my_cluster
[...]

Online: [ z1.example.com (1) z2.example.com (2) ]

Full list of resources:

smoke-apc (stonith:fence_apc): Started z1.example.com
Clone Set: locking-clone [locking]
Resource Group: locking:0
dlm (ocf::pacemaker:controld): Started z1.example.com
lvmlockd (ocf::heartbeat:lvmlockd): Started z1.example.com
Resource Group: locking:1
dlm (ocf::pacemaker:controld): Started z2.example.com
lvmlockd (ocf::heartbeat:lvmlockd): Started z2.example.com
Started: [ z1.example.com z2.example.com ]
```

9.

On one node of the cluster, create two shared volume groups. One volume group will contain two GFS2 file systems, and the other volume group will contain one GFS2 file system.

Note

If your LVM volume group contains one or more physical volumes that reside on remote block storage, such as an iSCSI target, Red Hat recommends that you ensure that the service starts before Pacemaker starts. For information about configuring startup order for a remote physical volume used by a Pacemaker cluster, see [Configuring startup order for resource dependencies not managed by Pacemaker](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_high_availability_clusters/assembly_determining-resource-order.adoc-configuring-and-managing-high-availability-clusters#proc_configuring-nonpacemaker-dependencies.adoc-determining-resource-order).

The following command creates the shared volume group `shared_vg1` on `/dev/vdb`.

```
[root@z1 ~]# **vgcreate --shared shared_vg1 /dev/vdb**
Physical volume "/dev/vdb" successfully created.
Volume group "shared_vg1" successfully created
VG shared_vg1 starting dlm lockspace
Starting locking. Waiting until locks are ready...
```

The following command creates the shared volume group `shared_vg2` on `/dev/vdc`.

```
[root@z1 ~]# **vgcreate --shared shared_vg2 /dev/vdc**
Physical volume "/dev/vdc" successfully created.
Volume group "shared_vg2" successfully created
VG shared_vg2 starting dlm lockspace
Starting locking. Waiting until locks are ready...
```

10.

On the second node in the cluster:

1.

If the use of a devices file is enabled with the `use_devicesfile = 1` parameter in the `lvm.conf` file, add the shared devices to the devices file This feature is enabled by default.

```
[root@z2 ~]# **lvmdevices --adddev /dev/vdb**
[root@z2 ~]# **lvmdevices --adddev /dev/vdc**
```

2.

Start the lock manager for each of the shared volume groups.

```
[root@z2 ~]# **vgchange --lockstart shared_vg1**
VG shared_vg1 starting dlm lockspace
Starting locking. Waiting until locks are ready...
[root@z2 ~]# **vgchange --lockstart shared_vg2**
VG shared_vg2 starting dlm lockspace
Starting locking. Waiting until locks are ready...
```

11.

On one node in the cluster, create the shared logical volumes and format the volumes with a GFS2 file system. One journal is required for each node that mounts the file system. Ensure that you create enough journals for each of the nodes in your cluster. The format of the lock table name is *ClusterName:FSName* where *ClusterName* is the name of the cluster for which the GFS2 file system is being created and *FSName* is the file system name, which must be unique for all `lock_dlm` file systems over the cluster.

```
[root@z1 ~]# **lvcreate --activate sy -L5G -n shared_lv1 shared_vg1**
Logical volume "shared_lv1" created.
[root@z1 ~]# **lvcreate --activate sy -L5G -n shared_lv2 shared_vg1**
Logical volume "shared_lv2" created.
[root@z1 ~]# **lvcreate --activate sy -L5G -n shared_lv1 shared_vg2**
Logical volume "shared_lv1" created.

[root@z1 ~]# **mkfs.gfs2 -j2 -p lock_dlm -t my_cluster:gfs2-demo1 /dev/shared_vg1/shared_lv1**
[root@z1 ~]# **mkfs.gfs2 -j2 -p lock_dlm -t my_cluster:gfs2-demo2 /dev/shared_vg1/shared_lv2**
[root@z1 ~]# **mkfs.gfs2 -j2 -p lock_dlm -t my_cluster:gfs2-demo3 /dev/shared_vg2/shared_lv1**
```

12.

Create an `LVM-activate` resource for each logical volume to automatically activate that logical volume on all nodes.

1.

Create an `LVM-activate` resource named `sharedlv1` for the logical volume `shared_lv1` in volume group `shared_vg1`. This command also creates the resource group `shared_vg1` that includes the resource. In this example, the resource group has the same name as the shared volume group that includes the logical volume.

```
[root@z1 ~]# **pcs resource create sharedlv1 --group shared_vg1 ocf:heartbeat:LVM-activate lvname=shared_lv1 vgname=shared_vg1 activation_mode=shared vg_access_mode=lvmlockd**
```

2.

Create an `LVM-activate` resource named `sharedlv2` for the logical volume `shared_lv2` in volume group `shared_vg1`. This resource will also be part of the resource group `shared_vg1`.

```
[root@z1 ~]# **pcs resource create sharedlv2 --group shared_vg1 ocf:heartbeat:LVM-activate lvname=shared_lv2 vgname=shared_vg1 activation_mode=shared vg_access_mode=lvmlockd**
```

3.

Create an `LVM-activate` resource named `sharedlv3` for the logical volume `shared_lv1` in volume group `shared_vg2`. This command also creates the resource group `shared_vg2` that includes the resource.

```
[root@z1 ~]# **pcs resource create sharedlv3 --group shared_vg2 ocf:heartbeat:LVM-activate lvname=shared_lv1 vgname=shared_vg2 activation_mode=shared vg_access_mode=lvmlockd**
```

13.

Clone the two new resource groups.

```
[root@z1 ~]# **pcs resource clone shared_vg1 interleave=true**
[root@z1 ~]# **pcs resource clone shared_vg2 interleave=true**
```

14.

Configure ordering constraints to ensure that the `locking` resource group that includes the `dlm` and `lvmlockd` resources starts first.

```
[root@z1 ~]# **pcs constraint order start locking-clone then shared_vg1-clone**
Adding locking-clone shared_vg1-clone (kind: Mandatory) (Options: first-action=start then-action=start)
[root@z1 ~]# **pcs constraint order start locking-clone then shared_vg2-clone**
Adding locking-clone shared_vg2-clone (kind: Mandatory) (Options: first-action=start then-action=start)
```

15.

Configure colocation constraints to ensure that the `vg1` and `vg2` resource groups start on the same node as the `locking` resource group.

```
[root@z1 ~]# **pcs constraint colocation add shared_vg1-clone with locking-clone**
[root@z1 ~]# **pcs constraint colocation add shared_vg2-clone with locking-clone**
```

16.

On both nodes in the cluster, verify that the logical volumes are active. There may be a delay of a few seconds.

```
[root@z1 ~]# **lvs**
LV VG Attr LSize
shared_lv1 shared_vg1 -wi-a----- 5.00g
shared_lv2 shared_vg1 -wi-a----- 5.00g
shared_lv1 shared_vg2 -wi-a----- 5.00g

[root@z2 ~]# **lvs**
LV VG Attr LSize
shared_lv1 shared_vg1 -wi-a----- 5.00g
shared_lv2 shared_vg1 -wi-a----- 5.00g
shared_lv1 shared_vg2 -wi-a----- 5.00g
```

17.

Create a file system resource to automatically mount each GFS2 file system on all nodes.

You should not add the file system to the `/etc/fstab` file because it will be managed as a Pacemaker cluster resource. Mount options can be specified as part of the resource configuration with `options=*options*`. Run the `pcs resource describe Filesystem` command to display the full configuration options.

The following commands create the file system resources. These commands add each resource to the resource group that includes the logical volume resource for that file system.

```
[root@z1 ~]# **pcs resource create sharedfs1 --group shared_vg1 ocf:heartbeat:Filesystem device="/dev/shared_vg1/shared_lv1" directory="/mnt/gfs1" fstype="gfs2" options=noatime op monitor interval=10s on-fail=fence**
[root@z1 ~]# **pcs resource create sharedfs2 --group shared_vg1 ocf:heartbeat:Filesystem device="/dev/shared_vg1/shared_lv2" directory="/mnt/gfs2" fstype="gfs2" options=noatime op monitor interval=10s on-fail=fence**
[root@z1 ~]# **pcs resource create sharedfs3 --group shared_vg2 ocf:heartbeat:Filesystem device="/dev/shared_vg2/shared_lv1" directory="/mnt/gfs3" fstype="gfs2" options=noatime op monitor interval=10s on-fail=fence**
```

**Verification steps**

1.

Verify that the GFS2 file systems are mounted on both nodes of the cluster.

```
[root@z1 ~]# **mount | grep gfs2**
/dev/mapper/shared_vg1-shared_lv1 on /mnt/gfs1 type gfs2 (rw,noatime,seclabel)
/dev/mapper/shared_vg1-shared_lv2 on /mnt/gfs2 type gfs2 (rw,noatime,seclabel)
/dev/mapper/shared_vg2-shared_lv1 on /mnt/gfs3 type gfs2 (rw,noatime,seclabel)

[root@z2 ~]# **mount | grep gfs2**
/dev/mapper/shared_vg1-shared_lv1 on /mnt/gfs1 type gfs2 (rw,noatime,seclabel)
/dev/mapper/shared_vg1-shared_lv2 on /mnt/gfs2 type gfs2 (rw,noatime,seclabel)
/dev/mapper/shared_vg2-shared_lv1 on /mnt/gfs3 type gfs2 (rw,noatime,seclabel)
```

2.

Check the status of the cluster.

```
[root@z1 ~]# **pcs status --full**
Cluster name: my_cluster
[...]

Full list of resources:

smoke-apc (stonith:fence_apc): Started z1.example.com
Clone Set: locking-clone [locking]
Resource Group: locking:0
dlm (ocf::pacemaker:controld): Started z2.example.com
lvmlockd (ocf::heartbeat:lvmlockd): Started z2.example.com
Resource Group: locking:1
dlm (ocf::pacemaker:controld): Started z1.example.com
lvmlockd (ocf::heartbeat:lvmlockd): Started z1.example.com
Started: [ z1.example.com z2.example.com ]
Clone Set: shared_vg1-clone [shared_vg1]
Resource Group: shared_vg1:0
sharedlv1 (ocf::heartbeat:LVM-activate): Started z2.example.com
sharedlv2 (ocf::heartbeat:LVM-activate): Started z2.example.com
sharedfs1 (ocf::heartbeat:Filesystem): Started z2.example.com
sharedfs2 (ocf::heartbeat:Filesystem): Started z2.example.com
Resource Group: shared_vg1:1
sharedlv1 (ocf::heartbeat:LVM-activate): Started z1.example.com
sharedlv2 (ocf::heartbeat:LVM-activate): Started z1.example.com
sharedfs1 (ocf::heartbeat:Filesystem): Started z1.example.com
sharedfs2 (ocf::heartbeat:Filesystem): Started z1.example.com
Started: [ z1.example.com z2.example.com ]
Clone Set: shared_vg2-clone [shared_vg2]
Resource Group: shared_vg2:0
sharedlv3 (ocf::heartbeat:LVM-activate): Started z2.example.com
sharedfs3 (ocf::heartbeat:Filesystem): Started z2.example.com
Resource Group: shared_vg2:1
sharedlv3 (ocf::heartbeat:LVM-activate): Started z1.example.com
sharedfs3 (ocf::heartbeat:Filesystem): Started z1.example.com
Started: [ z1.example.com z2.example.com ]

...
```

**Additional resources**

- [Configuring GFS2 file systems](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/index)
- [Configuring a Red Hat High Availability cluster on Microsoft Azure](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deploying_red_hat_enterprise_linux_9_on_microsoft_azure/configuring-rhel-high-availability-on-azure_cloud-content)
- [Configuring a Red Hat High Availability cluster on AWS](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deploying_red_hat_enterprise_linux_9_on_amazon_web_services/configuring-a-red-hat-high-availability-cluster-on-aws_deploying-a-virtual-machine-on-aws)
- [Configuring a Red Hat High Availability Cluster on Google Cloud Platform](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/deploying_red_hat_enterprise_linux_9_on_google_cloud_platform/configuring-rhel-ha-on-gcp_deploying-a-virtual-machine-on-aws)
- [Configuring shared block storage for a Red Hat High Availability cluster on Alibaba Cloud](https://access.redhat.com/articles/5371181)

## 8.2. Configuring an encrypted GFS2 file system in a cluster

You can create a Pacemaker cluster that includes a LUKS encrypted GFS2 file system with the following procedure. In this example, you create one GFS2 file systems on a logical volume and encrypt the file system. Encrypted GFS2 file systems are supported using the `crypt` resource agent, which provides support for LUKS encryption.

There are three parts to this procedure:

- Configuring a shared logical volume in a Pacemaker cluster
- Encrypting the logical volume and creating a `crypt` resource
- Formatting the encrypted logical volume with a GFS2 file system and creating a file system resource for the cluster

### 8.2.1. Configure a shared logical volume in a Pacemaker cluster

**Prerequisites**

- Install and start the cluster software on two cluster nodes and create a basic two-node cluster.
- Configure fencing for the cluster.

For information about creating a Pacemaker cluster and configuring fencing for the cluster, see [Creating a Red Hat High-Availability cluster with Pacemaker](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_high_availability_clusters/assembly_creating-high-availability-cluster-configuring-and-managing-high-availability-clusters).

**Procedure**

1.

On both nodes in the cluster, enable the repository for Resilient Storage that corresponds to your system architecture. For example, to enable the Resilient Storage repository for an x86_64 system, you can enter the following `subscription-manager` command:

```
# **subscription-manager repos --enable=rhel-9-for-x86_64-resilientstorage-rpms**
```

Note that the Resilient Storage repository is a superset of the High Availability repository. If you enable the Resilient Storage repository you do not also need to enable the High Availability repository.

2.

On both nodes of the cluster, install the `lvm2-lockd`, `gfs2-utils`, and `dlm` packages. To support these packages, you must be subscribed to the AppStream channel and the Resilient Storage channel.

```
# **dnf install lvm2-lockd gfs2-utils dlm**
```

3.

On both nodes of the cluster, set the `use_lvmlockd` configuration option in the `/etc/lvm/lvm.conf` file to `use_lvmlockd=1`.

```
...
use_lvmlockd = 1
...
```

4.

Set the global Pacemaker parameter `no-quorum-policy` to `freeze`.

Note

By default, the value of `no-quorum-policy` is set to `stop`, indicating that when quorum is lost, all the resources on the remaining partition will immediately be stopped. Typically this default is the safest and most optimal option, but unlike most resources, GFS2 requires quorum to function. When quorum is lost both the applications using the GFS2 mounts and the GFS2 mount itself cannot be correctly stopped. Any attempts to stop these resources without quorum will fail which will ultimately result in the entire cluster being fenced every time quorum is lost.

To address this situation, set `no-quorum-policy` to `freeze` when GFS2 is in use. This means that when quorum is lost, the remaining partition will do nothing until quorum is regained.

```
[root@z1 ~]# **pcs property set no-quorum-policy=freeze**
```

5.

Set up a `dlm` resource. This is a required dependency for configuring a GFS2 file system in a cluster. This example creates the `dlm` resource as part of a resource group named `locking`.

```
[root@z1 ~]# **pcs resource create dlm --group locking ocf:pacemaker:controld op monitor interval=30s on-fail=fence**
```

6.

Clone the `locking` resource group so that the resource group can be active on both nodes of the cluster.

```
[root@z1 ~]# **pcs resource clone locking interleave=true**
```

7.

Set up an `lvmlockd` resource as part of the group `locking`.

```
[root@z1 ~]# **pcs resource create lvmlockd --group locking ocf:heartbeat:lvmlockd op monitor interval=30s on-fail=fence**
```

8.

Check the status of the cluster to ensure that the `locking` resource group has started on both nodes of the cluster.

```
[root@z1 ~]# **pcs status --full**
Cluster name: my_cluster
[...]

Online: [ z1.example.com (1) z2.example.com (2) ]

Full list of resources:

smoke-apc (stonith:fence_apc): Started z1.example.com
Clone Set: locking-clone [locking]
Resource Group: locking:0
dlm (ocf::pacemaker:controld): Started z1.example.com
lvmlockd (ocf::heartbeat:lvmlockd): Started z1.example.com
Resource Group: locking:1
dlm (ocf::pacemaker:controld): Started z2.example.com
lvmlockd (ocf::heartbeat:lvmlockd): Started z2.example.com
Started: [ z1.example.com z2.example.com ]
```

9.

On one node of the cluster, create a shared volume group.

Note

If your LVM volume group contains one or more physical volumes that reside on remote block storage, such as an iSCSI target, Red Hat recommends that you ensure that the service starts before Pacemaker starts. For information about configuring startup order for a remote physical volume used by a Pacemaker cluster, see [Configuring startup order for resource dependencies not managed by Pacemaker](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_and_managing_high_availability_clusters/assembly_determining-resource-order.adoc-configuring-and-managing-high-availability-clusters#proc_configuring-nonpacemaker-dependencies.adoc-determining-resource-order).

The following command creates the shared volume group `shared_vg1` on `/dev/sda1`.

```
[root@z1 ~]# **vgcreate --shared shared_vg1 /dev/sda1**
Physical volume "/dev/sda1" successfully created.
Volume group "shared_vg1" successfully created
VG shared_vg1 starting dlm lockspace
Starting locking. Waiting until locks are ready...
```

10.

On the second node in the cluster:

1.

If the use of a devices file is enabled with the `use_devicesfile = 1` parameter in the `lvm.conf` file, add the shared device to the devices file on the second node in the cluster. This feature is enabled by default.

```
[root@z2 ~]# **lvmdevices --adddev /dev/sda1**
```

2.

Start the lock manager for the shared volume group.

```
[root@z2 ~]# **vgchange --lockstart shared_vg1**
VG shared_vg1 starting dlm lockspace
Starting locking. Waiting until locks are ready...
```

11.

On one node in the cluster, create the shared logical volume.

```
[root@z1 ~]# **lvcreate --activate sy -L5G -n shared_lv1 shared_vg1**
Logical volume "shared_lv1" created.
```

12.

Create an `LVM-activate` resource for the logical volume to automatically activate the logical volume on all nodes.

The following command creates an `LVM-activate` resource named `sharedlv1` for the logical volume `shared_lv1` in volume group `shared_vg1`. This command also creates the resource group `shared_vg1` that includes the resource. In this example, the resource group has the same name as the shared volume group that includes the logical volume.

```
[root@z1 ~]# **pcs resource create sharedlv1 --group shared_vg1 ocf:heartbeat:LVM-activate lvname=shared_lv1 vgname=shared_vg1 activation_mode=shared vg_access_mode=lvmlockd**
```

13.

Clone the new resource group.

```
[root@z1 ~]# **pcs resource clone shared_vg1 interleave=true**
```

14.

Configure an ordering constraints to ensure that the `locking` resource group that includes the `dlm` and `lvmlockd` resources starts first.

```
[root@z1 ~]# **pcs constraint order start locking-clone then shared_vg1-clone**
Adding locking-clone shared_vg1-clone (kind: Mandatory) (Options: first-action=start then-action=start)
```

15.

Configure a colocation constraints to ensure that the `vg1` and `vg2` resource groups start on the same node as the `locking` resource group.

```
[root@z1 ~]# **pcs constraint colocation add shared_vg1-clone with locking-clone**
```

**Verification steps**

On both nodes in the cluster, verify that the logical volume is active. There may be a delay of a few seconds.

```
[root@z1 ~]# **lvs**
LV VG Attr LSize
shared_lv1 shared_vg1 -wi-a----- 5.00g

[root@z2 ~]# **lvs**
LV VG Attr LSize
shared_lv1 shared_vg1 -wi-a----- 5.00g
```

### 8.2.2. Encrypt the logical volume and create a crypt resource

**Prerequisites**

- You have configured a shared logical volume in a Pacemaker cluster.

**Procedure**

1.

On one node in the cluster, create a new file that will contain the crypt key and set the permissions on the file so that it is readable only by root.

```
[root@z1 ~]# **touch /etc/crypt_keyfile**
[root@z1 ~]# **chmod 600 /etc/crypt_keyfile**
```

2.

Create the crypt key.

```
[root@z1 ~]# **dd if=/dev/urandom bs=4K count=1 of=/etc/crypt_keyfile**
1+0 records in
1+0 records out
4096 bytes (4.1 kB, 4.0 KiB) copied, 0.000306202 s, 13.4 MB/s
[root@z1 ~]# **scp /etc/crypt_keyfile root@z2.example.com:/etc/**
```

3.

Distribute the crypt keyfile to the other nodes in the cluster, using the `-p` parameter to preserve the permissions you set.

```
[root@z1 ~]# **scp -p /etc/crypt_keyfile root@z2.example.com:/etc/**
```

4.

Create the encrypted device on the LVM volume where you will configure the encrypted GFS2 file system.

```
[root@z1 ~]# **cryptsetup luksFormat /dev/shared_vg1/shared_lv1 --type luks2 --key-file=/etc/crypt_keyfile**
WARNING!
========
This will overwrite data on /dev/shared_vg1/shared_lv1 irrevocably.

Are you sure? (Type 'yes' in capital letters): YES
```

5.

Create the crypt resource as part of the `shared_vg1` volume group.

```
[root@z1 ~]# **pcs resource create crypt --group shared_vg1 ocf:heartbeat:crypt crypt_dev="luks_lv1" crypt_type=luks2 key_file=/etc/crypt_keyfile encrypted_dev="/dev/shared_vg1/shared_lv1"**
```

**Verification steps**

Ensure that the crypt resource has created the crypt device, which in this example is `/dev/mapper/luks_lv1`.

```
[root@z1 ~]# **ls -l /dev/mapper/**
...
lrwxrwxrwx 1 root root 7 Mar 4 09:52 luks_lv1 -> ../dm-3
...
```

### 8.2.3. Format the encrypted logical volume with a GFS2 file system and create a file system resource for the cluster

**Prerequisites**

- You have encrypted the logical volume and created a crypt resource.

**Procedure**

1.

On one node in the cluster, format the volume with a GFS2 file system. One journal is required for each node that mounts the file system. Ensure that you create enough journals for each of the nodes in your cluster. The format of the lock table name is *ClusterName:FSName* where *ClusterName* is the name of the cluster for which the GFS2 file system is being created and *FSName* is the file system name, which must be unique for all `lock_dlm` file systems over the cluster.

```
[root@z1 ~]# **mkfs.gfs2 -j3 -p lock_dlm -t my_cluster:gfs2-demo1 /dev/mapper/luks_lv1**
/dev/mapper/luks_lv1 is a symbolic link to /dev/dm-3
This will destroy any data on /dev/dm-3
Are you sure you want to proceed? [y/n] y
Discarding device contents (may take a while on large devices): Done
Adding journals: Done
Building resource groups: Done
Creating quota file: Done
Writing superblock and syncing: Done
Device: /dev/mapper/luks_lv1
Block size: 4096
Device size: 4.98 GB (1306624 blocks)
Filesystem size: 4.98 GB (1306622 blocks)
Journals: 3
Journal size: 16MB
Resource groups: 23
Locking protocol: "lock_dlm"
Lock table: "my_cluster:gfs2-demo1"
UUID: de263f7b-0f12-4d02-bbb2-56642fade293
```

2.

Create a file system resource to automatically mount the GFS2 file system on all nodes.

Do not add the file system to the `/etc/fstab` file because it will be managed as a Pacemaker cluster resource. Mount options can be specified as part of the resource configuration with `options=*options*`. Run the `pcs resource describe Filesystem` command for full configuration options.

The following command creates the file system resource. This command adds the resource to the resource group that includes the logical volume resource for that file system.

```
[root@z1 ~]# **pcs resource create sharedfs1 --group shared_vg1 ocf:heartbeat:Filesystem device="/dev/mapper/luks_lv1" directory="/mnt/gfs1" fstype="gfs2" options=noatime op monitor interval=10s on-fail=fence**
```

**Verification steps**

1.

Verify that the GFS2 file system is mounted on both nodes of the cluster.

```
[root@z1 ~]# **mount | grep gfs2**
/dev/mapper/luks_lv1 on /mnt/gfs1 type gfs2 (rw,noatime,seclabel)

[root@z2 ~]# **mount | grep gfs2**
/dev/mapper/luks_lv1 on /mnt/gfs1 type gfs2 (rw,noatime,seclabel)
```

2.

Check the status of the cluster.

```
[root@z1 ~]# **pcs status --full**
Cluster name: my_cluster
[...]

Full list of resources:

smoke-apc (stonith:fence_apc): Started z1.example.com
Clone Set: locking-clone [locking]
Resource Group: locking:0
dlm (ocf::pacemaker:controld): Started z2.example.com
lvmlockd (ocf::heartbeat:lvmlockd): Started z2.example.com
Resource Group: locking:1
dlm (ocf::pacemaker:controld): Started z1.example.com
lvmlockd (ocf::heartbeat:lvmlockd): Started z1.example.com
Started: [ z1.example.com z2.example.com ]
Clone Set: shared_vg1-clone [shared_vg1]
Resource Group: shared_vg1:0
sharedlv1 (ocf::heartbeat:LVM-activate): Started z2.example.com
crypt (ocf::heartbeat:crypt) Started z2.example.com
sharedfs1 (ocf::heartbeat:Filesystem): Started z2.example.com
Resource Group: shared_vg1:1
sharedlv1 (ocf::heartbeat:LVM-activate): Started z1.example.com
crypt (ocf::heartbeat:crypt) Started z1.example.com
sharedfs1 (ocf::heartbeat:Filesystem): Started z1.example.com
Started: [z1.example.com z2.example.com ]
...
```

**Additional resources**

- [Configuring GFS2 file systems](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/index)

# Chapter 9. GFS2 tracepoints and the glock debugfs interface

This documentation on both the GFS2 tracepoints and the glock `debugfs` interface is intended for advanced users who are familiar with file system internals and who would like to learn more about the design of GFS2 and how to debug GFS2-specific issues.

The following sections describe GFS2 tracepoints and the GFS2 `glocks` file.

## 9.1. GFS2 tracepoint types

There are currently three types of GFS2 tracepoints: *glock* (pronounced "gee-lock") tracepoints, *bmap* tracepoints and *log* tracepoints. These can be used to monitor a running GFS2 file system. Tracepoints are particularly useful when a problem, such as a hang or performance issue, is reproducible and thus the tracepoint output can be obtained during the problematic operation. In GFS2, glocks are the primary cache control mechanism and they are the key to understanding the performance of the core of GFS2. The bmap (block map) tracepoints can be used to monitor block allocations and block mapping (lookup of already allocated blocks in the on-disk metadata tree) as they happen and check for any issues relating to locality of access. The log tracepoints keep track of the data being written to and released from the journal and can provide useful information about that part of GFS2.

The tracepoints are designed to be as generic as possible. This should mean that it will not be necessary to change the API during the course of Red Hat Enterprise Linux 9. On the other hand, users of this interface should be aware that this is a debugging interface and not part of the normal Red Hat Enterprise Linux 9 API set, and as such Red Hat makes no guarantees that changes in the GFS2 tracepoints interface will not occur.

Tracepoints are a generic feature of Red Hat Enterprise Linux and their scope goes well beyond GFS2. In particular they are used to implement the `blktrace` infrastructure and the `blktrace` tracepoints can be used in combination with those of GFS2 to gain a fuller picture of the system performance. Due to the level at which the tracepoints operate, they can produce large volumes of data in a very short period of time. They are designed to put a minimum load on the system when they are enabled, but it is inevitable that they will have some effect. Filtering events by a variety of means can help reduce the volume of data and help focus on obtaining just the information which is useful for understanding any particular situation.

## 9.2. Tracepoints

The tracepoints can be found under the `/sys/kernel/debug/tracing/` directory assuming that `debugfs` is mounted in the standard place at the `/sys/kernel/debug` directory. The `events` subdirectory contains all the tracing events that may be specified and, provided the `gfs2` module is loaded, there will be a `gfs2` subdirectory containing further subdirectories, one for each GFS2 event. The contents of the `/sys/kernel/debug/tracing/events/gfs2` directory should look roughly like the following:

```
[root@chywoon gfs2]# **ls**
enable gfs2_bmap gfs2_glock_queue gfs2_log_flush
filter gfs2_demote_rq gfs2_glock_state_change gfs2_pin
gfs2_block_alloc gfs2_glock_put gfs2_log_blocks gfs2_promote
```

To enable all the GFS2 tracepoints, enter the following command:

```
[root@chywoon gfs2]# **echo -n 1 >/sys/kernel/debug/tracing/events/gfs2/enable**
```

To enable a specific tracepoint, there is an `enable` file in each of the individual event subdirectories. The same is true of the `filter` file which can be used to set an event filter for each event or set of events. The meaning of the individual events is explained in more detail below.

The output from the tracepoints is available in ASCII or binary format. This appendix does not currently cover the binary interface. The ASCII interface is available in two ways. To list the current content of the ring buffer, you can enter the following command:

```
[root@chywoon gfs2]# **cat /sys/kernel/debug/tracing/trace**
```

This interface is useful in cases where you are using a long-running process for a certain period of time and, after some event, want to look back at the latest captured information in the buffer. An alternative interface, `/sys/kernel/debug/tracing/trace_pipe`, can be used when all the output is required. Events are read from this file as they occur; there is no historical information available through this interface. The format of the output is the same from both interfaces and is described for each of the GFS2 events in the later sections of this appendix.

A utility called `trace-cmd` is available for reading tracepoint data. For more information about this utility, see [http://lwn.net/Articles/341902/](http://lwn.net/Articles/341902/). The `trace-cmd` utility can be used in a similar way to the `strace` utility, for example to run a command while gathering trace data from various sources.

## 9.3. Glocks

To understand GFS2, the most important concept to understand, and the one which sets it aside from other file systems, is the concept of glocks. In terms of the source code, a glock is a data structure that brings together the DLM and caching into a single state machine. Each glock has a 1:1 relationship with a single DLM lock, and provides caching for that lock state so that repetitive operations carried out from a single node of the file system do not have to repeatedly call the DLM, and thus they help avoid unnecessary network traffic. There are two broad categories of glocks, those which cache metadata and those which do not. The inode glocks and the resource group glocks both cache metadata, other types of glocks do not cache metadata. The inode glock is also involved in the caching of data in addition to metadata and has the most complex logic of all glocks.

**Table 9.1. Glock Modes and DLM Lock Modes**

| Glock mode | DLM lock mode | Notes
|

UN

|

IV/NL

|

Unlocked (no DLM lock associated with glock or NL lock depending on I flag)

|

SH

|

PR

|

Shared (protected read) lock

|

EX

|

EX

|

Exclusive lock

|

DF

|

CW

|

Deferred (concurrent write) used for Direct I/O and file system freeze

Glocks remain in memory until either they are unlocked (at the request of another node or at the request of the VM) and there are no local users. At that point they are removed from the glock hash table and freed. When a glock is created, the DLM lock is not associated with the glock immediately. The DLM lock becomes associated with the glock upon the first request to the DLM, and if this request is successful then the 'I' (initial) flag will be set on the glock. The "Glock Flags" table in [The glock debugfs interface](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/con_gfs2-tracepoints-configuring-gfs2-file-systems#ap-glock-debugfs-gfs2) shows the meanings of the different glock flags. Once the DLM has been associated with the glock, the DLM lock will always remain at least at NL (Null) lock mode until the glock is to be freed. A demotion of the DLM lock from NL to unlocked is always the last operation in the life of a glock.

Each glock can have a number of "holders" associated with it, each of which represents one lock request from the higher layers. System calls relating to GFS2 queue and dequeue holders from the glock to protect the critical section of code.

The glock state machine is based on a work queue. For performance reasons, tasklets would be preferable; however, in the current implementation we need to submit I/O from that context which prohibits their use.

Note

Workqueues have their own tracepoints which can be used in combination with the GFS2 tracepoints.

The following table shows what state may be cached under each of the glock modes and whether that cached state may be dirty. This applies to both inode and resource group locks, although there is no data component for the resource group locks, only metadata.

**Table 9.2. Glock Modes and Data Types**

| Glock mode | Cache Data | Cache Metadata | Dirty Data | Dirty Metadata
|

UN

|

No

|

No

|

No

|

No

|

SH

|

Yes

|

Yes

|

No

|

No

|

DF

|

No

|

Yes

|

No

|

No

|

EX

|

Yes

|

Yes

|

Yes

|

Yes

## 9.4. The glock debugfs interface

The glock `debugfs` interface allows the visualization of the internal state of the glocks and the holders and it also includes some summary details of the objects being locked in some cases. Each line of the file either begins G: with no indentation (which refers to the glock itself) or it begins with a different letter, indented with a single space, and refers to the structures associated with the glock immediately above it in the file (H: is a holder, I: an inode, and R: a resource group). Here is an example of what the content of this file might look like:

```
G: s:SH n:5/75320 f:I t:SH d:EX/0 a:0 r:3
H: s:SH f:EH e:0 p:4466 [postmark] gfs2_inode_lookup+0x14e/0x260 [gfs2]
G: s:EX n:3/258028 f:yI t:EX d:EX/0 a:3 r:4
H: s:EX f:tH e:0 p:4466 [postmark] gfs2_inplace_reserve_i+0x177/0x780 [gfs2]
R: n:258028 f:05 b:22256/22256 i:16800
G: s:EX n:2/219916 f:yfI t:EX d:EX/0 a:0 r:3
I: n:75661/219916 t:8 f:0x10 d:0x00000000 s:7522/7522
G: s:SH n:5/127205 f:I t:SH d:EX/0 a:0 r:3
H: s:SH f:EH e:0 p:4466 [postmark] gfs2_inode_lookup+0x14e/0x260 [gfs2]
G: s:EX n:2/50382 f:yfI t:EX d:EX/0 a:0 r:2
G: s:SH n:5/302519 f:I t:SH d:EX/0 a:0 r:3
H: s:SH f:EH e:0 p:4466 [postmark] gfs2_inode_lookup+0x14e/0x260 [gfs2]
G: s:SH n:5/313874 f:I t:SH d:EX/0 a:0 r:3
H: s:SH f:EH e:0 p:4466 [postmark] gfs2_inode_lookup+0x14e/0x260 [gfs2]
G: s:SH n:5/271916 f:I t:SH d:EX/0 a:0 r:3
H: s:SH f:EH e:0 p:4466 [postmark] gfs2_inode_lookup+0x14e/0x260 [gfs2]
G: s:SH n:5/312732 f:I t:SH d:EX/0 a:0 r:3
H: s:SH f:EH e:0 p:4466 [postmark] gfs2_inode_lookup+0x14e/0x260 [gfs2]
```

The above example is a series of excerpts (from an approximately 18MB file) generated by the command `cat /sys/kernel/debug/gfs2/unity:myfs/glocks >my.lock` during a run of the postmark benchmark on a single node GFS2 file system. The glocks in the figure have been selected in order to show some of the more interesting features of the glock dumps.

The glock states are either EX (exclusive), DF (deferred), SH (shared) or UN (unlocked). These states correspond directly with DLM lock modes except for UN which may represent either the DLM null lock state, or that GFS2 does not hold a DLM lock (depending on the I flag as explained above). The s: field of the glock indicates the current state of the lock and the same field in the holder indicates the requested mode. If the lock is granted, the holder will have the H bit set in its flags (f: field). Otherwise, it will have the W wait bit set.

The n: field (number) indicates the number associated with each item. For glocks, that is the type number followed by the glock number so that in the above example, the first glock is n:5/75320; which indicates an `iopen` glock which relates to inode 75320. In the case of inode and `iopen` glocks, the glock number is always identical to the inode’s disk block number.

Note

The glock numbers (n: field) in the debugfs glocks file are in hexadecimal, whereas the tracepoints output lists them in decimal. This is for historical reasons; glock numbers were always written in hex, but decimal was chosen for the tracepoints so that the numbers could easily be compared with the other tracepoint output (from `blktrace` for example) and with output from `stat`(1).

The full listing of all the flags for both the holder and the glock are set out in the "Glock Flags" table, below, and the "Glock Holder Flags" table in [Glock holders](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/con_gfs2-tracepoints-configuring-gfs2-file-systems#ap-glock-holders-gfs2). The content of lock value blocks is not currently available through the glock `debugfs` interface. The following table shows the meanings of the different glock types.

**Table 9.3. Glock Types**

| Type number | Lock type | Use
|

1

|

trans

|

Transaction lock

|

2

|

inode

|

Inode metadata and data

|

3

|

rgrp

|

Resource group metadata

|

4

|

meta

|

The superblock

|

5

|

iopen

|

Inode last closer detection

|

6

|

flock

|

`flock`(2) syscall

|

8

|

quota

|

Quota operations

|

9

|

journal

|

Journal mutex

One of the more important glock flags is the l (locked) flag. This is the bit lock that is used to arbitrate access to the glock state when a state change is to be performed. It is set when the state machine is about to send a remote lock request through the DLM, and only cleared when the complete operation has been performed. Sometimes this can mean that more than one lock request will have been sent, with various invalidations occurring between times.

The following table shows the meanings of the different glock flags.

**Table 9.4. Glock Flags**

| Flag | Name | Meaning
|

d

|

Pending demote

|

A deferred (remote) demote request

|

D

|

Demote

|

A demote request (local or remote)

|

f

|

Log flush

|

The log needs to be committed before releasing this glock

|

F

|

Frozen

|

Replies from remote nodes ignored - recovery is in progress.

|

i

|

Invalidate in progress

|

In the process of invalidating pages under this glock

|

I

|

Initial

|

Set when DLM lock is associated with this glock

|

l

|

Locked

|

The glock is in the process of changing state

|

L

|

LRU

|

Set when the glock is on the LRU list`

|

o

|

Object

|

Set when the glock is associated with an object (that is, an inode for type 2 glocks, and a resource group for type 3 glocks)

|

p

|

Demote in progress

|

The glock is in the process of responding to a demote request

|

q

|

Queued

|

Set when a holder is queued to a glock, and cleared when the glock is held, but there are no remaining holders. Used as part of the algorithm the calculates the minimum hold time for a glock.

|

r

|

Reply pending

|

Reply received from remote node is awaiting processing

|

y

|

Dirty

|

Data needs flushing to disk before releasing this glock

When a remote callback is received from a node that wants to get a lock in a mode that conflicts with that being held on the local node, then one or other of the two flags D (demote) or d (demote pending) is set. In order to prevent starvation conditions when there is contention on a particular lock, each lock is assigned a minimum hold time. A node which has not yet had the lock for the minimum hold time is allowed to retain that lock until the time interval has expired.

If the time interval has expired, then the D (demote) flag will be set and the state required will be recorded. In that case the next time there are no granted locks on the holders queue, the lock will be demoted. If the time interval has not expired, then the d (demote pending) flag is set instead. This also schedules the state machine to clear d (demote pending) and set D (demote) when the minimum hold time has expired.

The I (initial) flag is set when the glock has been assigned a DLM lock. This happens when the glock is first used and the I flag will then remain set until the glock is finally freed (which the DLM lock is unlocked).

## 9.5. Glock holders

The following table shows the meanings of the different glock holder flags.

**Table 9.5. Glock Holder Flags**

| Flag | Name | Meaning
|

a

|

Async

|

Do not wait for glock result (will poll for result later)

|

A

|

Any

|

Any compatible lock mode is acceptable

|

c

|

No cache

|

When unlocked, demote DLM lock immediately

|

e

|

No expire

|

Ignore subsequent lock cancel requests

|

E

|

Exact

|

Must have exact lock mode

|

F

|

First

|

Set when holder is the first to be granted for this lock

|

H

|

Holder

|

Indicates that requested lock is granted

|

p

|

Priority

|

Enqueue holder at the head of the queue

|

t

|

Try

|

A "try" lock

|

T

|

Try 1CB

|

A "try" lock that sends a callback

|

W

|

Wait

|

Set while waiting for request to complete

The most important holder flags are H (holder) and W (wait) as mentioned earlier, since they are set on granted lock requests and queued lock requests respectively. The ordering of the holders in the list is important. If there are any granted holders, they will always be at the head of the queue, followed by any queued holders.

If there are no granted holders, then the first holder in the list will be the one that triggers the next state change. Since demote requests are always onsidered higher priority than requests from the file system, that might not always directly result in a change to the state requested.

The glock subsystem supports two kinds of "try" lock. These are useful both because they allow the taking of locks out of the normal order (with suitable back-off and retry) and because they can be used to help avoid resources in use by other nodes. The normal t (try) lock is just what its name indicates; it is a "try" lock that does not do anything special. The T (`try 1CB`) lock, on the other hand, is identical to the t lock except that the DLM will send a single callback to current incompatible lock holders. One use of the T (`try 1CB`) lock is with the `iopen` locks, which are used to arbitrate among the nodes when an inode’s `i_nlink` count is zero, and determine which of the nodes will be responsible for deallocating the inode. The `iopen` glock is normally held in the shared state, but when the `i_nlink` count becomes zero and `→evict_inode`() is called, it will request an exclusive lock with T (`try 1CB`) set. It will continue to deallocate the inode if the lock is granted. If the lock is not granted it will result in the node(s) which were preventing the grant of the lock marking their glock(s) with the D (demote) flag, which is checked at `→drop_inode`() time in order to ensure that the deallocation is not forgotten.

This means that inodes that have zero link count but are still open will be deallocated by the node on which the final `close`() occurs. Also, at the same time as the inode’s link count is decremented to zero the inode is marked as being in the special state of having zero link count but still in use in the resource group bitmap. This functions like the ext3 file system3’s orphan list in that it allows any subsequent reader of the bitmap to know that there is potentially space that might be reclaimed, and to attempt to reclaim it.

## 9.6. Glock tracepoints

The tracepoints are also designed to be able to confirm the correctness of the cache control by combining them with the `blktrace` output and with knowledge of the on-disk layout. It is then possible to check that any given I/O has been issued and completed under the correct lock, and that no races are present.

The `gfs2_glock_state_change` tracepoint is the most important one to understand. It tracks every state change of the glock from initial creation right through to the final demotion which ends with `gfs2_glock_put` and the final NL to unlocked transition. The l (locked) glock flag is always set before a state change occurs and will not be cleared until after it has finished. There are never any granted holders (the H glock holder flag) during a state change. If there are any queued holders, they will always be in the W (waiting) state. When the state change is complete then the holders may be granted which is the final operation before the l glock flag is cleared.

The `gfs2_demote_rq` tracepoint keeps track of demote requests, both local and remote. Assuming that there is enough memory on the node, the local demote requests will rarely be seen, and most often they will be created by `umount` or by occasional memory reclaim. The number of remote demote requests is a measure of the contention between nodes for a particular inode or resource group.

The `gfs2_glock_lock_time` tracepoint provides information about the time taken by requests to the DLM. The blocking (`b`) flag was introduced into the glock specifically to be used in combination with this tracepoint.

When a holder is granted a lock, `gfs2_promote` is called, this occurs as the final stages of a state change or when a lock is requested which can be granted immediately due to the glock state already caching a lock of a suitable mode. If the holder is the first one to be granted for this glock, then the f (first) flag is set on that holder. This is currently used only by resource groups.

## 9.7. Bmap tracepoints

Block mapping is a task central to any file system. GFS2 uses a traditional bitmap-based system with two bits per block. The main purpose of the tracepoints in this subsystem is to allow monitoring of the time taken to allocate and map blocks.

The `gfs2_bmap` tracepoint is called twice for each bmap operation: once at the start to display the bmap request, and once at the end to display the result. This makes it easy to match the requests and results together and measure the time taken to map blocks in different parts of the file system, different file offsets, or even of different files. It is also possible to see what the average extent sizes being returned are in comparison to those being requested.

The `gfs2_rs` tracepoint traces block reservations as they are created, used, and destroyed in the block allocator.

To keep track of allocated blocks, `gfs2_block_alloc` is called not only on allocations, but also on freeing of blocks. Since the allocations are all referenced according to the inode for which the block is intended, this can be used to track which physical blocks belong to which files in a live file system. This is particularly useful when combined with `blktrace`, which will show problematic I/O patterns that may then be referred back to the relevant inodes using the mapping gained by means this tracepoint.

Direct I/O (`iomap`) is an alternative cache policy which allows file data transfers to happen directly between disk and the user’s buffer. This has benefits in situations where cache hit rate is expected to be low. Both `gfs2_iomap_start` and `gfs2_iomap_end` tracepoints trace these operations and can be used to keep track of mapping using Direct I/O, the positions on the file system of the Direct I/O along with the operation type.

## 9.8. Log tracepoints

The tracepoints in this subsystem track blocks being added to and removed from the journal (`gfs2_pin`), as well as the time taken to commit the transactions to the log (`gfs2_log_flush`). This can be very useful when trying to debug journaling performance issues.

The `gfs2_log_blocks` tracepoint keeps track of the reserved blocks in the log, which can help show if the log is too small for the workload, for example.

The `gfs2_ail_flush` tracepoint is similar to the `gfs2_log_flush` tracepoint in that it keeps track of the start and end of flushes of the AIL list. The AIL list contains buffers which have been through the log, but have not yet been written back in place and this is periodically flushed in order to release more log space for use by the file system, or when a process requests a `sync` or `fsync`.

## 9.9. Glock statistics

GFS2 maintains statistics that can help track what is going on within the file system. This allows you to spot performance issues.

GFS2 maintains two counters:

- `dcount`, which counts the number of DLM operations requested. This shows how much data has gone into the mean/variance calculations.
- `qcount`, which counts the number of `syscall` level operations requested. Generally `qcount` will be equal to or greater than `dcount`.

In addition, GFS2 maintains three mean/variance pairs. The mean/variance pairs are smoothed exponential estimates and the algorithm used is the one used to calculate round trip times in network code.

The mean and variance pairs maintained in GFS2 are not scaled, but are in units of integer nanoseconds.

- srtt/srttvar: Smoothed round trip time for non-blocking operations
- srttb/srttvarb: Smoothed round trip time for blocking operations
- irtt/irttvar: Inter-request time (for example, time between DLM requests)

A non-blocking request is one which will complete right away, whatever the state of the DLM lock in question. That currently means any requests when (a) the current state of the lock is exclusive (b) the requested state is either null or unlocked or (c) the "try lock" flag is set. A blocking request covers all the other lock requests.

Larger times are better for IRTTs, whereas smaller times are better for the RTTs.

Statistics are kept in two `sysfs` files:

- The `glstats` file. This file is similar to the `glocks` file, except that it contains statistics, with one glock per line. The data is initialized from "per cpu" data for that glock type for which the glock is created (aside from counters, which are zeroed). This file may be very large.
- The `lkstats` file. This contains "per cpu" stats for each glock type. It contains one statistic per line, in which each column is a cpu core. There are eight lines per glock type, with types following on from each other.

## 9.10. References

For more information about tracepoints and the GFS2 `glocks` file, see the following resources:

- For information about glock internal locking rules, see [https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/filesystems/gfs2-glocks.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/filesystems/gfs2-glocks.rst).
- For information about event tracing, see [https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/trace/events.rst](https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git/tree/Documentation/trace/events.rst).
- For information about the `trace-cmd` utility, see [http://lwn.net/Articles/341902/](http://lwn.net/Articles/341902/).

# Chapter 10. Monitoring and analyzing GFS2 file systems using Performance Co-Pilot (PCP)

Performance Co-Pilot (PCP) can help with monitoring and analyzing GFS2 file systems. Monitoring of GFS2 file systems in PCP is provided by the GFS2 PMDA module in Red Hat Enterprise Linux which is available through the `pcp-pmda-gfs2` package.

The GFS2 PMDA provides a number of metrics given by the GFS2 statistics provided in the `debugfs` subsystem. When installed, the PMDA exposes values given in the `glocks`, `glstats`, and `sbstats` files. These report sets of statistics on each mounted GFS2 filesystem. The PMDA also makes use of the GFS2 kernel tracepoints exposed by the Kernel Function Tracer (`ftrace`).

## 10.1. Installing the GFS2 PMDA

In order to operate correctly, The GFS2 PMDA requires that the `debugfs` file system is mounted. If the `debugfs` file system is not mounted, run the following commands before installing the GFS2 PMDA:

```
# **mkdir /sys/kernel/debug**
# **mount -t debugfs none /sys/kernel/debug**
```

The GFS2 PMDA is not enabled as part of the default installation. In order to make use of GFS2 metric monitoring through PCP you must enable it after installation.

Run the following commands to install PCP and enable the GFS2 PMDA. Note that the PMDA install script must be run as root.

```
# **dnf install pcp pcp-pmda-gfs2**
# **cd /var/lib/pcp/pmdas/gfs2**
# **./Install**
Updating the Performance Metrics Name Space (PMNS) ...
Terminate PMDA if already installed ...
Updating the PMCD control file, and notifying PMCD ...
Check gfs2 metrics have appeared ... 346 metrics and 255 values
```

## 10.2. Displaying information about the available performance metrics with the pminfo tool

The `pminfo` tool displays information about the available performance metrics. The following examples show different GFS2 metrics you can display with this tool.

### 10.2.1. Examining the number of glock structures that currently exist per file system

The GFS2 glock metrics give insights to the number of glock structures currently incore for each mounted GFS2 file system and their locking states. In GFS2, a glock is a data structure that brings together the DLM and caching into a single state machine. Each glock has a 1:1 mapping with a single DLM lock and provides caching for the lock states so that repetitive operations carried out on a single node do not have to repeatedly call the DLM, reducing unnecessary network traffic.

The following `pminfo` command displays a list of the number of glocks per mounted GFS2 file system by their lock mode.

```
# **pminfo -f gfs2.glocks**

gfs2.glocks.total
inst [0 or "afc_cluster:data"] value 43680
inst [1 or "afc_cluster:bin"] value 2091

gfs2.glocks.shared
inst [0 or "afc_cluster:data"] value 25
inst [1 or "afc_cluster:bin"] value 25

gfs2.glocks.unlocked
inst [0 or "afc_cluster:data"] value 43652
inst [1 or "afc_cluster:bin"] value 2063

gfs2.glocks.deferred
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.glocks.exclusive
inst [0 or "afc_cluster:data"] value 3
inst [1 or "afc_cluster:bin"] value 3
```

### 10.2.2. Examining the number of glock structures that exist per file system by type

The GFS2 glstats metrics give counts of each type of glock which exist for each files ystem, a large number of these will normally be of either the inode (inode and metadata) or resource group (resource group metadata) type.

The following `pminfo` command displays a list of the number of each type of Glock per mounted GFS2 file system.

```
# **pminfo -f gfs2.glstats**

gfs2.glstats.total
inst [0 or "afc_cluster:data"] value 43680
inst [1 or "afc_cluster:bin"] value 2091

gfs2.glstats.trans
inst [0 or "afc_cluster:data"] value 3
inst [1 or "afc_cluster:bin"] value 3

gfs2.glstats.inode
inst [0 or "afc_cluster:data"] value 17
inst [1 or "afc_cluster:bin"] value 17

gfs2.glstats.rgrp
inst [0 or "afc_cluster:data"] value 43642
inst [1 or "afc_cluster:bin"] value 2053

gfs2.glstats.meta
inst [0 or "afc_cluster:data"] value 1
inst [1 or "afc_cluster:bin"] value 1

gfs2.glstats.iopen
inst [0 or "afc_cluster:data"] value 16
inst [1 or "afc_cluster:bin"] value 16

gfs2.glstats.flock
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.glstats.quota
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.glstats.journal
inst [0 or "afc_cluster:data"] value 1
inst [1 or "afc_cluster:bin"] value 1
```

### 10.2.3. Checking the number of glock structures that are in a wait state

The most important holder flags are H (holder: indicates that requested lock is granted) and W (wait: set while waiting for request to complete). These flags are set on granted lock requests and queued lock requests, respectively.

The following `pminfo` command displays a list of the number of glocks with the Wait (W) holder flag for each mounted GFS2 file system.

```
# **pminfo -f gfs2.holders.flags.wait**

gfs2.holders.flags.wait
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0
```

If you do see a number of waiting requests queued on a resource group lock there may be a number of reasons for this. One is that there are a large number of nodes compared to the number of resource groups in the file system. Another is that the file system may be very nearly full (requiring, on average, longer searches for free blocks). The situation in both cases can be improved by adding more storage and using the `gfs2_grow` command to expand the file system.

### 10.2.4. Checking file system operation latency using the kernel tracepoint based metrics

The GFS2 PMDA supports collecting of metrics from the GFS2 kernel tracepoints. By default the reading of these metrics is disabled. Activating these metrics turns on the GFS2 kernel tracepoints when the metrics are collected in order to populate the metric values. This could have a small effect on performance throughput when these Kernel Tracepoint metrics are enabled.

PCP provides the `pmstore` tool, which allows you to modify PMDA settings based on metric values. The `gfs2.control.*` metrics allow the toggling of GFS2 kernel tracepoints. The following example uses the `pmstore` command to enable all of the GFS2 kernel tracepoints.

```
# **pmstore gfs2.control.tracepoints.all 1**
gfs2.control.tracepoints.all old value=0 new value=1
```

When this command is run, the PMDA switches on all of the GFS2 tracepoints in the `debugfs` file system. The "Complete Metric List" table in [Complete listing of available metrics for GFS2 in PCP](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/assembly_analyzing-gfs2-with-pcp-configuring-gfs2-file-systems#ref_available-gfs2-PCP-metrics-analyzing-gfs2-with-pcp) explains each of the control tracepoints and their usage, An explanation on the effect of each control tracepoint and its available options is also available through the help switch in `pminfo`.

The GFS2 promote metrics count the number of promote requests on the file system. These requests are separated by the number of requests that have occurred on the first attempt and “others” which are granted after their initial promote request. A drop in the number of first time promotes with a rise in “other” promotes can indicate issues with file contention.

The GFS2 demote request metrics, like the promote request metrics, count the number of demote requests which occur on the file system. These, however, are also split between requests that have come from the current node and requests that have come from other nodes on the system. A large number of demote requests from remote nodes can indicate contention between two nodes for a given resource group.

The `pminfo` tool displays information about the available performance metrics. This procedure displays a list of the number of glocks with the Wait (W) holder flag for each mounted GFS2 file system. The following `pminfo` command displays a list of the number of glocks with the Wait (W) holder flag for each mounted GFS2 file system.

```
# **pminfo -f gfs2.latency.grant.all gfs2.latency.demote.all**

gfs2.latency.grant.all
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.latency.demote.all
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0
```

It is a good idea to determine the general values observed when the workload is running without issues to be able to notice changes in performance when these values differ from their normal range.

For example, you might notice a change in the number of promote requests waiting to complete rather than completing on first attempt, which the output from following command would allow you to determine.

```
# **pminfo -f gfs2.latency.grant.all gfs2.latency.demote.all**

gfs2.tracepoints.promote.other.null_lock
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.tracepoints.promote.other.concurrent_read
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.tracepoints.promote.other.concurrent_write
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.tracepoints.promote.other.protected_read
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.tracepoints.promote.other.protected_write
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.tracepoints.promote.other.exclusive
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0
```

The output from following command would allow you to determine a large increase in remote demote requests (especially if from other cluster nodes).

```
# **pminfo -f gfs2.tracepoints.demote_rq.requested**

gfs2.tracepoints.demote_rq.requested.remote
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0

gfs2.tracepoints.demote_rq.requested.local
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0
```

The output from the following command could indicate an unexplained increase in log flushes.

```
# **pminfo -f gfs2.tracepoints.log_flush.total**]

gfs2.tracepoints.log_flush.total
inst [0 or "afc_cluster:data"] value 0
inst [1 or "afc_cluster:bin"] value 0
```

## 10.3. Complete listing of available metrics for GFS2 in PCP

The following table describes the full list of performance metrics given by the `pcp-pmda-gfs2` package for GFS2 file systems.

**Table 10.1. Complete Metric List**

| Metric Name | Description
|

`gfs2.glocks.*`

|

Metrics regarding the information collected from the glock stats file (`glocks`) which count the number of glocks in each state that currently exists for each GFS2 file system currently mounted on the system.

|

`gfs2.glocks.flags.*`

|

Range of metrics counting the number of glocks that exist with the given glocks flags

|

`gfs2.holders.*`

|

Metrics regarding the information collected from the glock stats file (`glocks`) which counts the number of glocks with holders in each lock state that currently exists for each GFS2 file system currently mounted on the system.

|

`gfs2.holders.flags.*`

|

Range of metrics counting the number of glocks holders with the given holder flags

|

`gfs2.sbstats.*`

|

Timing metrics regarding the information collected from the superblock stats file (`sbstats`) for each GFS2 file system currently mounted on the system.

|

`gfs2.glstats.*`

|

Metrics regarding the information collected from the glock stats file (`glstats`) which count the number of each type of glock that currently exists for each GFS2 file system currently mounted on the system.

|

`gfs2.latency.grant.*`

|

A derived metric making use of the data from both the `gfs2_glock_queue` and `gfs2_glock_state_change` tracepoints to calculate an average latency in microseconds for glock grant requests to be completed for each mounted file system. This metric is useful for discovering potential slowdowns on the file system when the grant latency increases.

|

`gfs2.latency.demote.*`

|

A derived metric making use of the data from both the `gfs2_glock_state_change` and `gfs2_demote_rq` tracepoints to calculate an average latency in microseconds for glock demote requests to be completed for each mounted file system. This metric is useful for discovering potential slowdowns on the file system when the demote latency increases.

|

`gfs2.latency.queue.*`

|

A derived metric making use of the data from the `gfs2_glock_queue` tracepoint to calculate an average latency in microseconds for glock queue requests to be completed for each mounted file system.

|

`gfs2.worst_glock.*`

|

A derived metric making use of the data from the `gfs2_glock_lock_time` tracepoint to calculate a perceived “current worst glock” for each mounted file system. This metric is useful for discovering potential lock contention and file system slowdown if the same lock is suggested multiple times.

|

`gfs2.tracepoints.*`

|

Metrics regarding the output from the GFS2 `debugfs` tracepoints for each file system currently mounted on the system. Each sub-type of these metrics (one of each GFS2 tracepoint) can be individually controlled whether on or off using the control metrics.

|

`gfs2.control.*`

|

Configuration metrics which are used to switch on or off metric recording in the PMDA. Conrol metricsare toggled by means of the `pmstore` tool.

## 10.4. Performing minimal PCP setup to gather file system data

This procedure outlines instructions on how to install a minimal PCP setup to collect statistics on Red Hat Enterprise Linux. This setup involves adding the minimum number of packages on a production system needed to gather data for further analysis.

The resulting `tar.gz` archive of the `pmlogger` output can be analyzed by using further PCP tools and can be compared with other sources of performance information.

**Procedure**

1.

Install the required PCP packages.

```
# **dnf install pcp pcp-pmda-gfs2**
```

2.

Activate the GFS2 module for PCP.

```
# **cd /var/lib/pcp/pmdas/gfs2**
# **./Install**
```

3.

Start both the `pmcd` and `pmlogger` services.

```
# **systemctl start pmcd.service**
# **systemctl start pmlogger.service**
```

4. Perform operations on the GFS2 file system.
5.

Stop both the `pmcd` and `pmlogger` services.

```
# **systemctl stop pmcd.service**
# **systemctl stop pmlogger.service**
```

6.

Collect the output and save it to a `tar.gz` file named based on the host name and the current date and time.

```
# **cd /var/log/pcp/pmlogger**
# **tar -czf $(hostname).$(date+%F-%Hh%M).pcp.tar.gz $(hostname)**
```

## 10.5. Additional resources

- [GFS2 tracepoints and the glock debugfs interface](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/configuring_gfs2_file_systems/con_gfs2-tracepoints-configuring-gfs2-file-systems).
- [Monitoring performance with Performance Co-Pilot](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/9/html/monitoring_and_managing_system_status_and_performance/monitoring-performance-with-performance-co-pilot_monitoring-and-managing-system-status-and-performance)
- [Index of Performance Co-Pilot(PCP) articles, solutions, tutorials and white papers](https://access.redhat.com/articles/1145953)

# Legal Notice

Copyright © 2024 Red Hat, Inc. The text of and illustrations in this document are licensed by Red Hat under a Creative Commons Attribution–Share Alike 3.0 Unported license ("CC-BY-SA"). An explanation of CC-BY-SA is available at [http://creativecommons.org/licenses/by-sa/3.0/](http://creativecommons.org/licenses/by-sa/3.0/). In accordance with CC-BY-SA, if you distribute this document or an adaptation of it, you must provide the URL for the original version. Red Hat, as the licensor of this document, waives the right to enforce, and agrees not to assert, Section 4d of CC-BY-SA to the fullest extent permitted by applicable law. Red Hat, Red Hat Enterprise Linux, the Shadowman logo, the Red Hat logo, JBoss, OpenShift, Fedora, the Infinity logo, and RHCE are trademarks of Red Hat, Inc., registered in the United States and other countries. Linux® is the registered trademark of Linus Torvalds in the United States and other countries. Java® is a registered trademark of Oracle and/or its affiliates. XFS® is a trademark of Silicon Graphics International Corp. or its subsidiaries in the United States and/or other countries. MySQL® is a registered trademark of MySQL AB in the United States, the European Union and other countries. Node.js® is an official trademark of Joyent. Red Hat is not formally related to or endorsed by the official Joyent Node.js open source or commercial project. The OpenStack® Word Mark and OpenStack logo are either registered trademarks/service marks or trademarks/service marks of the OpenStack Foundation, in the United States and other countries and are used with the OpenStack Foundation's permission. We are not affiliated with, endorsed or sponsored by the OpenStack Foundation, or the OpenStack community. All other trademarks are the property of their respective owners.

###

- [Downloads](https://access.redhat.com/downloads/)
- [Subscriptions](https://access.redhat.com/management)
- [Support Cases](https://access.redhat.com/support)
- [Customer Service](https://access.redhat.com/support/customer-service)
- [Product Documentation](https://access.redhat.com/documentation)

### Help

- [Contact Customer Portal](https://access.redhat.com/support/contact/)
- [Customer Portal FAQ](https://access.redhat.com/articles/33844)
- [Log-in Assistance](https://access.redhat.com/help/login_assistance)

### Site Info

- [Trust Red Hat](https://www.redhat.com/en/trust)
- [Browser Support Policy](https://www.redhat.com/en/about/browser-support)
- [Accessibility](https://www.redhat.com/en/about/digital-accessibility)
- [Awards and Recognition](https://access.redhat.com/recognition/)
- [Colophon](https://access.redhat.com/help/colophon/)

### Related Sites

- [redhat.com](https://www.redhat.com/)
- [developers.redhat.com](http://developers.redhat.com/)
- [connect.redhat.com](https://connect.redhat.com/)
- [cloud.redhat.com](https://cloud.redhat.com/)

### Systems Status

-

### About

- [Red Hat Subscription Value](https://access.redhat.com/subscription-value)
- [About Red Hat](https://www.redhat.com/about/)
- [Red Hat Jobs](http://jobs.redhat.com)

### Red Hat legal and privacy links

- [About Red Hat](https://redhat.com/en/about/company)
- [Jobs](https://redhat.com/en/jobs)
- [Events](https://redhat.com/en/events)
- [Locations](https://redhat.com/en/about/office-locations)
- [Contact Red Hat](https://redhat.com/en/contact)
- [Red Hat Blog](https://redhat.com/en/blog)
- [Diversity, equity, and inclusion](https://redhat.com/en/about/our-culture/diversity-equity-inclusion)
- [Cool Stuff Store](https://coolstuff.redhat.com/)
- [Red Hat Summit](https://www.redhat.com/en/summit)

Copyright © 2024 Red Hat, Inc.

### Red Hat legal and privacy links

- [Privacy statement](https://redhat.com/en/about/privacy-policy)
- [Terms of use](https://redhat.com/en/about/terms-use)
- [All policies and guidelines](https://redhat.com/en/about/all-policies-guidelines)
- [Digital accessibility](https://redhat.com/en/about/digital-accessibility)
-
