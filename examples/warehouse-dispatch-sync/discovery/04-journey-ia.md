---
stage: 4
skill: psych-driven-journey-ia
status: validated
created: 2026-12-08
updated: 2026-12-08
primary_user: "Warehouse Dispatch Lead (shift coordinator assigning daily truck loads)"
main_action: "Confirm and lock a validated daily dispatch manifest synced to driver manifests and ERP order status"
methods_used:
  - Journey Mapping
  - Information Architecture
  - Hick's Law
  - Service Blueprint
evidence_counts:
  user_fact: 4
  field_evidence: 4
  research: 0
  hypothesis: 2
---
# Journey and Information Architecture

## Primary Journey

| Step | User action | Doubt reduced | Proof used | Content needed |
| --- | --- | --- | --- | --- |
| 1 | Opens Today's Queue at 05:30 and checks the ERP sync banner | "Are all confirmed ERP orders actually here, and how fresh is this list?" | Sync banner displays exact ERP pull timestamp and total order count matching the ERP open-order count [USER-FACT] | Sync status badge, timestamp, order count, manual "Sync Now / Upload CSV" fallback |
| 2 | Reviews highlighted post-cutoff ERP revisions | "Did Sales change any order after I started planning?" | Revision diff badge highlights changed SKU quantities in amber with old vs new values side by side [FIELD-EVIDENCE] | Revision alert strip, old-vs-new quantity diff |
| 3 | Assigns queued orders to refrigerated truck routes | "Am I overloading a van or assigning the same order twice?" | Live total carton weight vs van capacity bar per truck, and assigned orders leave the unassigned queue immediately [HYPOTHESIS] | Unassigned queue, truck capacity meters, one-click route assignment |
| 4 | Runs pre-lock validation check on the Truck Loads view | "Did I miss any order or leave an unreviewed ERP revision?" | Pre-lock summary shows 0 unassigned priority orders and 0 unacknowledged revisions before enabling Lock [FIELD-EVIDENCE] | Pre-lock checklist summary, explicit Lock Manifest button |
| 5 | Confirms and locks the daily dispatch manifest | "Will drivers and the ERP actually receive this exact locked version?" | System returns a locked manifest ID, dispatches per-driver manifest links, and shows ERP write-back confirmation per order [FIELD-EVIDENCE] | Lock receipt, driver dispatch status, ERP write-back log |
| 6 | Monitors driver acknowledgements in Exceptions & Sync Log | "Did every driver open their manifest before leaving the bay?" | Driver acknowledgement timestamp appears beside each truck route; unacknowledged routes surface at the top [HYPOTHESIS] | Driver ack status list, one-click copyable text fallback |

## Information Architecture

- **Organisation:** Three top-level operational views matching the Dispatch Lead's morning mental model: **Today's Queue** (inbound ERP orders + revisions), **Truck Loads** (per-van assignment and capacity), and **Exceptions & Sync Log** (driver acknowledgements, ERP write-back retries, and CSV fallback). [USER-FACT]
- **Labelling:** Uses warehouse terms from interviews ("Truck Route", "Carton Weight", "Late ERP Edit", "Manifest Locked") rather than database terms ("payload", "webhook", "record_id"). [FIELD-EVIDENCE]
- **Navigation:** Persistent three-tab header with a live ERP sync indicator; **Hick's Law** applied in Step 3 by grouping unassigned orders by delivery zone instead of one flat 60-row list. [USER-FACT]
- **Search:** Instant order-number / customer-name filter bar at the top of Today's Queue for rapid lookup during driver phone calls. [USER-FACT]
- **Service Blueprint Handoffs:** Locking a manifest (Step 5) triggers two backstage integrations: outbound driver manifest dispatch via WhatsApp/web link and outbound ERP status update (`Ready for Dispatch`), with failed calls routed to Exceptions & Sync Log.

## Edge Cases

### Incomplete Input or Interrupted Workflow

If the Dispatch Lead is interrupted mid-assignment by a bay issue, draft truck assignments auto-save locally and on the server without locking or dispatching anything to drivers or the ERP. What the design must provide: auto-saved draft state per shift and a clear "Draft — Not Sent to Drivers" banner.

### Cost, Effort, or Switching Resistance

During the first two weeks, a Dispatch Lead under 06:30 time pressure may try to revert to Excel. What the design must provide: keyboard-fast bulk zone assignment, zero mandatory extra fields beyond truck route, and a one-click printable/copyable summary so the new flow is strictly faster than copy-pasting CSVs.

### Trust or Data Accuracy Doubt

If the Dispatch Lead suspects an order quantity does not match the ERP, every order row displays its ERP order ID, last-modified timestamp, and a one-click "Re-pull from ERP" check so accuracy is verifiable in two seconds without opening the ERP separately.

### Repeat User and Integration Failure Recovery

If the ERP API or driver messaging webhook fails during the 05:30–07:00 window, the Dispatch Lead can upload the ERP CSV export directly into Today's Queue, lock the manifest, and copy formatted per-driver text lists with one click while ERP write-back queues automatically for retry in Exceptions & Sync Log.

## Content Requirements

| Page or section | Journey step | Job | Proof it must carry | Provided by |
| --- | --- | --- | --- | --- |
| Today's Queue | 1, 2 | Verify ERP completeness and spot late edits | ERP sync timestamp, order count, old-vs-new revision diff | Accounting ERP integration |
| Truck Loads | 3, 4 | Assign orders fast without double-booking or overloading | Van capacity limits, live weight sum, 0-unassigned check | Operations manager (van capacities) + System |
| Lock Receipt & Sync Log | 5, 6 | Prove manifests reached drivers and ERP | Locked manifest ID, driver ack timestamps, ERP write-back status | System integration log |

## Methods Used

- **Journey Mapping** (Nielsen Norman Group, 2016): mapped all six morning dispatch steps with explicit doubt/friction and system proof per step.
- **Information Architecture** (Morville and Rosenfeld, 2015): organised views around the Dispatch Lead's mental model and warehouse vocabulary.
- **Hick's Law** (Hick, 1952): grouped unassigned orders by delivery zone to speed up truck assignment under morning time pressure.
- **Service Blueprint** (Nielsen Norman Group, 2017): traced frontstage manifest lock to backstage driver notification and ERP write-back integrations.

## Open Risks

- Driver acknowledgement via link tap is untested and remains a hypothesis; the one-click copyable WhatsApp text fallback ensures operations are not blocked if drivers ignore the link.
- Hub 2 and Hub 3 Dispatch Leads were not interviewed; card sorting or a 1-hub pilot should validate whether zone-first grouping fits all three hubs.
