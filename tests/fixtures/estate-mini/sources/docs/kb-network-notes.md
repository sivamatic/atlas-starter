---
id: kb-network-notes
title: Network team notes
kind: memo
owner: it-network
version: "1.0"
effective: 2026-08-01
status: current
supersedes: ""
acl: it-staff
render: [md]
defects: [D-015]
---
## Notes

The GP on the SSLVPN sends RADIUS to the IdP; the NAC checks the MDM posture via SCEP before the DHCP lease, and the WAN SLA for the MPLS and SD-WAN links is tracked in the NOC with SNMP and the SIEM.

## More

BGP on the DMZ edge and the SASE PoP both use the same ACL set; see the CMDB CI for the RFC.
