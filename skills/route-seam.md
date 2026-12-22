# Route the seam

Use this before a routing packet crosses groups. Inside one group, use [route the act](route-act.md).

The sending supervisor writes the packet. A drafter does not. The packet names a unique packet id, the originating request id, the authenticated sending supervisor, the artifact ids and immutable revisions, the evidence ids, one class, the conflict id if one exists, and the one decision requested. The runtime binds these fields to the environment and permits only the intended sender and receiver to append transitions. A repeated packet id resumes the existing route; it does not open another decision or reuse acceptance for a different revision.

The class is one of: policy meaning, ownership, standard conflict, metric definition, glossary alignment, privacy overlap, control gap, evidence sufficiency, certification, exception, regulatory scope.

| Packet | Next act |
| --- | --- |
| Ids and one class are present | Accept the packet. Route that class. Grant nothing |
| One field is missing, and this packet has not been returned before | Return the packet once. Name that field |
| The same gap remains, or the packet was already refused | Refuse the packet. Do not send it again under a new name |
| The packet asks the receiver to publish, certify, or accept risk by accepting it | Refuse the packet |
| The packet asks to add a purpose, a transfer, a credential, a tool, or another permission | Refuse the packet or split the decision. Packet acceptance grants none of them |

Accepting a packet does not close the issue. The matching owner still decides. A privacy overlap that changes a metric names both the compliance owner and the program owner. One decision does not cover the other promise.

The cross-domain detector may write the conflict record that the packet points at. The detector does not edit either artifact.
