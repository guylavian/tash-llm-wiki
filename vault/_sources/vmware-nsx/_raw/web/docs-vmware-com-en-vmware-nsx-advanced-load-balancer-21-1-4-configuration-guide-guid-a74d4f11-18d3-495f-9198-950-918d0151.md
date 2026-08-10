How to check if a BGP session doesn’t come up:

1.

Doublecheck the configuration on the router and NSX Advanced Load Balancer. Make sure that the peer IPs, subnets, and AS numbers are correct.

2.

Verify the MD5 passwords are the same on the router and NSX Advanced Load Balancer.

3.

Run “show serviceengine bgp” to determine the state of the BGP session initiated by the NSX Advanced Load Balancer SE.

4.

Verify there are no ACLs/route maps on the router preventing the sessions/advertisements.

5.

Additionally, if needed, check the packet capture using tcpdump (tcpdump -M ) on the router and check BGP negotiations.

**

#####

#####

:

#####

|

x

#####

" "?
