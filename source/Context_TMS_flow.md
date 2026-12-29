# TMS flow: context for agents

Read this file to understand the order-to-delivery flow between the warehouse system and the TMS. It needs no other file.

**How to read the labels**

- **[S]** Stated by the product owner. Later statements replace earlier ones; this file holds the latest. Treat as fact.
- **[A]** Assumed while making the demo video. Not confirmed. Ask the product owner before building on it.

Anything not covered here is unknown. See "Open questions" rather than guessing.

## 1. Summary

Three systems share the work. Orders, statuses and results pass between them, with no retyping of orders. [S]

| System | Used by | Does [S] |
| --- | --- | --- |
| **WMS** | Warehouse team | Creates and groups orders; reserves stock; runs picking and outbound checks; records shipments; restocks returns |
| **TMS on the web** | Dispatchers | Creates delivery orders; inherits order groups from the WMS; plans truck trips; sends delivery results to the WMS |
| **TMS app** | Drivers and delivery staff | Accepts trips; confirms pickup and handover; records proof of delivery and cash; records exceptions with a reason |

One order, from creation to result [S]:

1. Create order (WMS)
2. Group orders (WMS)
3. Create delivery orders (TMS web)
4. Reserve, pick, check (WMS)
5. Plan trip (TMS web, truck only)
6. Pick up and deliver (TMS app)
7. Collect results (TMS web)
8. Restock returns (WMS)

## 2. Terms

| Term | Meaning |
| --- | --- |
| Order | Created in the WMS. Shown as `SO-xxxx` in the video [A: number format] |
| Delivery order (DO) | Created by the TMS from an order. Shown as `DO-xxxx` [A: number format] |
| Order group | Orders grouped by the WMS, by delivery staff [S] |
| MDO | Master delivery order: the group as the TMS inherits it. A group of delivery orders picked and handed over together [S] |
| Trip | Truck delivery orders grouped by location in the TMS [S]. Shown as `TR-xxx` [A: number format] |
| DC | Distribution center: the warehouse that has the trucks |
| Drop-off point | Place where a driver hands goods back to delivery staff [S] |
| COD | Cash on delivery |

**An MDO and a trip are different things.** An MDO is made in the WMS before picking, by delivery staff. A trip is made in the TMS after goods are ready, by location, for trucks only.

## 3. Roles

**Drivers and delivery staff (NVGH) are different people.** [S]

| Role | Uses | Does [S] |
| --- | --- | --- |
| Warehouse team | WMS | Creates and groups orders, picks, counts, restocks returns |
| Dispatcher | TMS web | Reviews the recommended trips, adjusts them, sends them to drivers. Manages capacity when a driver carries several trips at once |
| Delivery staff (NVGH) | TMS app | Accept MDOs, pick up goods at the warehouse, hand truck goods to the driver, deliver motorbike and drop-off orders, record results |
| Truck driver | TMS app | Accepts trips, receives goods from delivery staff, drives to the drop-off point or the customer. Delivers on the direct route |
| Customer | none | Receives goods, pays, may accept only part or return goods |

## 4. Main flow

### Step 1. Create the order (WMS)
- Orders are created in the WMS and reach the TMS automatically. [S]

### Step 2. Group the orders (WMS)
- The WMS groups orders by delivery staff. [S]

### Step 3. Create delivery orders (TMS web)
- The TMS creates a delivery order for each order, with status **New**. [S] It shows customer, address and delivery date. [S]
- The TMS inherits each WMS group as an MDO. It does not group these orders itself. [S]
- Delivery staff can preview upcoming deliveries on their phones. [S]

### Step 4. Reserve, pick, check (WMS)
1. The WMS checks stock for the group. [S]
2. The group is confirmed and its stock reserved, before picking starts. [S]
3. Staff pick by group and scan each box. TMS status: **Picked**. [S]
4. Staff count the goods and confirm. TMS status: **Ready to ship**. [S]

**If stock is short:** the short order waits for another group, and the rest of the group goes ahead. [S] The WMS does this regrouping. [S] The video also shows the order leaving its MDO in the TMS. [A]

### Step 5. Plan the trip (TMS web, truck only)
- Motorbike orders skip this step. Delivery staff accept the MDO in the TMS once it is Ready to ship. [S]
- Motorbike or truck depends on the delivery staff. [S] So all orders in one MDO go by the same kind of vehicle. [A: inferred]
- The TMS groups truck orders by location and recommends trips. The dispatcher decides. [S]
- The recommendation is the **lowest-cost plan**. It considers [S]:
  - latitude and longitude of each stop
  - weight and volume limits of each truck
  - trucks available, and how many to use
  - delivery windows, driver hours, truck bans
- The dispatcher can group automatically or by hand, adjust the trips, and send each trip to its driver in one click. [S]
- One driver can carry several trips at once. In that case the **dispatcher** manages capacity. [S]
- The driver sees the number of orders and the load, and accepts in the app. [S] The video shows several trips accepted together. [A]

### Step 6. Pick up and deliver (TMS app)

**Pickup.** Delivery staff check the goods at the warehouse and confirm. The WMS records the shipment as **Shipped**. [S] For truck goods, delivery staff hand the goods to the driver. [S]

**Three routes to the customer [S]:**

| Route | Trip planning | How goods move | Who delivers |
| --- | --- | --- | --- |
| Motorbike | Not needed | Delivery staff accept the MDO once it is Ready to ship | Delivery staff |
| Truck to a drop-off point | Grouped by location | Driver hands goods back to delivery staff there; both confirm in the app | Delivery staff |
| Truck to the customer | Grouped by location | Driver goes straight to the customer, with no drop-off point | Truck driver |

Each distribution center sets its truck stops: drop-off point or customer. [S]

**At the customer.** Same steps for delivery staff and for a driver who delivers [S]:

1. Check in: confirm arrival
2. Hand over the goods
3. Take photos of the paperwork and goods, as proof of delivery
4. Confirm the cash on delivery collected

**When the delivery does not go to plan [S]:**

| Case | The app records | What happens next |
| --- | --- | --- |
| Partial delivery | The quantity delivered and a reason | Remaining goods go back into stock |
| Return | A reason | Goods go back into stock |
| New delivery date | A reason | The order goes back to trip planning |

The reasons shown in the video (Wrong item, Damaged box, Not needed) are [A].

**Cash.** Cash on delivery is handed in at the warehouse and reconciled with accounting. [S]

### Steps 7 and 8. Collect results and restock returns
- The TMS sends delivery results to the WMS. [S]
- Returned goods are received, scanned and put back on the rack, so inventory matches reality. [S]

## 5. Who holds the goods, by route

```text
Motorbike:            warehouse -> delivery staff -> customer
Truck to drop-off:    warehouse -> delivery staff -> driver -> delivery staff at drop-off -> customer
Truck to customer:    warehouse -> delivery staff -> driver -> customer
```

## 6. Statuses

`New` → `Picked` → `Ready to ship` → `Completed` or `Partially delivered` [S]

| Status | Meaning |
| --- | --- |
| New | The TMS has created the delivery order |
| Picked | The warehouse has finished picking |
| Ready to ship | Goods are counted and confirmed |
| Completed | Delivered in full |
| Partially delivered | Only part was accepted |

- Returned, rescheduled, failed and cancelled orders each have their own status. [S] The exact names are not given.
- `Shipped` is a **WMS** record made at pickup. [S] Its TMS counterpart is not given.
- "Picking", "Delivering", "MDO accepted" and "New date" are labels from the video only. [A]
- Older versions of the video (v1 to v3) say "Ready for pickup". That name is replaced by **Ready to ship**.

## 7. Data exchanged

What moves is [S]. How it moves (interface, payloads, error handling) is not specified.

| Direction | When | Data |
| --- | --- | --- |
| WMS → TMS | Order created and grouped | The order and its group |
| WMS → TMS | Stock short | The order that leaves its group [A] |
| WMS → TMS | Picking done | Picked |
| WMS → TMS | Count confirmed | Ready to ship |
| TMS → WMS | Pickup confirmed | Shipment, recorded as Shipped |
| TMS → WMS | Delivery finished | Delivery results and returned goods |
| TMS web → app | Trip sent | Trip, number of orders, load |
| App → TMS web | At each stop | Check-in, photos, quantities, reasons, cash |

## 8. Worked example in the video (sample data only)

All values are invented. Do not use them as defaults or rules. The slide deck uses a different sample plan.

- MDO 1 has `DO-2041` to `DO-2043` and goes by motorbike.
- `SO-1049` is short on stock, so it waits. The rest of its group goes ahead.
- Nine truck orders form three trips. The DC has three 1-ton, two 2-ton and one 5-ton truck; the TMS recommends using 2 of 6.
- Automatic plan: driver 1 (1-ton, 70% full) has `TR-018`. Driver 2 (2-ton, 99% full) has `TR-019` and `TR-020`.
- The dispatcher moves `DO-2047` from `TR-020` to `TR-018`: driver 1 is at 920 kg, 92%; driver 2 at 1,760 kg, 88%.
- `DO-2043` is partially delivered: 2 of 3 boxes accepted, 1 returned to stock.

## 9. Open questions

1. How are orders assigned to delivery staff before the WMS groups them: area, fixed customers, workload?
2. When an order waits for another group, how is the next group chosen, and does it stay with the same delivery staff member?
3. Which costs count in the lowest-cost plan: distance, fuel, cost per truck, driver time?
4. Can a trip mix orders from several MDOs? The video assumes it can.
5. Do manual changes that go over capacity or break a delivery window get blocked, or only flagged?
6. What happens when a driver declines a trip, or goods are missing at pickup or handover?
7. Is the handover from delivery staff to driver at the warehouse confirmed in the app, and by whom?
8. Is the delivery staff member at the drop-off point the same person who handed the goods to the driver?
9. A motorbike order with a new delivery date also "goes back to trip planning", but motorbike orders skip that step. Does it go back to grouping instead?
10. What are the exact names of the returned, rescheduled, failed and cancelled statuses?
11. Who records the cash handed in at the warehouse, in which system, and what happens if the amounts differ?

## 10. Related files

- `source/TMS_demo_script.md`: script of the demo video, scene by scene
- `video-tms/renders/tms-demo-v4.mp4`: the current video (3:11)
- `PROGRESS.md`: how to rebuild the video
