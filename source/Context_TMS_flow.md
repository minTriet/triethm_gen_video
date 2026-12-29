# TMS flow: context for agents

Read this file to understand the order-to-delivery flow between the warehouse system and the TMS. It needs no other file.

**How to read the labels**

- **[S]** Stated by the product owner, in the demo script or in later requests. Later statements replace earlier ones. Treat as fact.
- **[A]** Assumed while making the demo video. Not confirmed. Ask the product owner before building on it.

Anything not covered here is unknown. See "Open questions" rather than guessing.

**Latest corrections from the product owner [S].** These replace the original script:

1. The truck driver and the delivery staff member are two different people. Delivery staff hand the goods to the driver.
2. One driver can carry the goods of several trips.
3. Orders are grouped in the WMS. The TMS inherits that grouping and does not create it.

## 1. Summary

A warehouse picks, dispatches and delivers many orders every day. Two systems share the work:

- **WMS** (warehouse management system): owns orders at creation, order groups, stock, picking, outbound checks and inventory. [S]
- **TMS** (transport management system): owns delivery orders, trips, driver and delivery apps, and delivery results. [S]

One flow connects them: order in the WMS → delivery order in the TMS → orders grouped, stock reserved and goods picked in the WMS, with the groups inherited by the TMS → trip planned in the TMS → goods delivered → result and returns back in the WMS. [S]

## 2. Terms

| Term | Meaning |
| --- | --- |
| Order | Customer order created in the WMS. Shown as `SO-xxxx` in the video [A: number format] |
| Delivery order (DO) | Created by the TMS, one per order [S]. Shown as `DO-xxxx` [A: number format] |
| Group | Set of orders made by the WMS for stock reservation and picking. The TMS inherits it [S] |
| Trip | Set of truck delivery orders grouped by location in the TMS [S]. One driver can carry several trips [S]. Shown as `TR-xxx` [A: number format] |
| DC | Distribution center: the warehouse that has the trucks |
| Drop-off point | Place in the city where the truck driver hands goods to delivery staff [S] |
| COD | Cash on delivery, collected by delivery staff [S] |

**Group and trip are different things.** The WMS makes groups before picking, to reserve stock. The TMS makes trips after goods are ready, to plan transport. How the two relate is not specified.

## 3. Roles

| Role | Uses | Does |
| --- | --- | --- |
| Warehouse admin | WMS | Creates orders. The script shows an employee at the WMS screen as an order appears [S]; the role name is [A] |
| Warehouse staff | WMS, handheld scanner | Pick, count, confirm ready, hand over at pickup, restock returns [S] |
| Dispatcher | TMS | Plans trips, adjusts them, sends them to drivers [S] |
| Truck driver | TMS app | A different person from the delivery staff. Accepts one or more trips, receives goods from delivery staff at the warehouse, drives to the drop-off point, hands goods over [S] |
| Delivery staff (NVGH) | TMS app | A different person from the driver. Check goods at the warehouse, hand truck goods to the driver, accept goods at the drop-off point; deliver, take photos, collect cash, record exceptions [S] |
| Customer | none | Receives goods, pays, may accept only part or return goods [S] |

## 4. Main flow

### Step 1. Order created
- Orders are created in the WMS and sent to the TMS automatically, with no retyping. [S]

### Step 2. Delivery order created
- The TMS creates a delivery order for each order, with customer name, address, delivery date and status **New**. [S]
- Delivery staff can preview upcoming deliveries on their phones. [S]

### Step 3. Grouping and stock reservation
- The WMS groups the orders and reserves stock. [S]
- The TMS inherits the groups from the WMS. It does not group orders itself at this step. [S]
- Short stock: the orders are regrouped to fit, then confirmed. [S] The WMS does the regrouping: this follows from grouping being a WMS task, but was not stated. [A]
- How regrouping works: the order that cannot be filled moves to a "Next group" and the rest of its group goes ahead. [A]
- The rule for forming groups is not specified. The location rule in step 6 is for trips, not for these groups.

### Step 4. Picking
- Warehouse staff pick group by group and scan each box. [S]
- When picking is done, the status in the TMS changes to **Picked** right away. [S]

### Step 5. Outbound check
- Staff count the goods in the outbound area and confirm. [S]
- The delivery orders in the TMS change to **Ready for pickup**, so dispatchers know what can go out. [S]

### Step 6. Trip planning
1. **Split by vehicle.** Orders divide into motorbike and truck. [S] The rule that decides this is not specified.
2. **Motorbike orders** go straight out for delivery, with no trip planning. [S]
3. **Truck orders** are grouped into trips by location, using the latitude and longitude of each stop. [S]
4. **Recommendation.** The TMS recommends how to group, based on truck size, how many trucks the DC has, and how many trucks should be used. [S]
5. **Automatic or manual.** The user can let the system group automatically or do it manually. [S] In the video the manual mode starts from the recommended plan and the dispatcher drags orders between trips. [A]
6. **Capacity.** Trips are planned against vehicle capacity. [S] Weight as the measure is [A].
7. **Assign drivers.** One driver can carry the goods of several trips. [S] Capacity is then checked against the total of all trips on that truck. [A]
8. **Send.** One click sends the trips to their drivers. [S]

### Step 7. Driver accepts the trips
- The driver sees the number of orders and the load size, and accepts in the app. [S]
- With several trips, the video shows them accepted together, with totals. [A]
- What happens if a driver declines is not specified.

### Step 8. Pickup at the warehouse
- Delivery staff count the goods with warehouse staff and tap **Pickup complete**. [S]
- Small parcels go on motorbikes, larger boxes on the truck. [S]
- For truck goods, delivery staff hand the goods to the driver. [S] No app confirmation for this handover was described.
- The WMS records the shipment at the same moment, as **Shipped**. [S]

### Step 9. Handover at the drop-off point (truck orders only)
- The driver confirms arrival, unloads, and hands the goods to delivery staff. [S]
- Delivery staff check and accept the orders. Both sides confirm in the app. [S]

### Step 10. Delivery to the customer
In this order: check in on arrival, hand over the goods, take photos of the paperwork and goods as proof of delivery, confirm the cash collected. [S] The delivery order becomes **Completed**. [S]

### Step 11. Exceptions at delivery
Every case is recorded on the spot, with a reason. [S]

| Case | What is recorded |
| --- | --- |
| Partial delivery | Edited delivered quantity and a reason; status **Partially delivered** [S] |
| Return | A reason [S]; the final status is not specified |
| New delivery date | A reason [S]; "New date" appears as a label in the video [A] |

The reason list in the video (Wrong item, Damaged box, Not needed) is [A].

### Step 12. Results back to the warehouse
- The TMS sends delivery results to the WMS. [S]
- Returned goods are received, scanned and put back on the rack, so inventory matches reality. [S]

## 5. Paths by vehicle

```text
Common:     order (WMS) -> delivery order (TMS) -> group -> reserve stock (WMS)
            -> pick -> check -> Ready for pickup

Motorbike:  -> pickup by delivery staff ------------------------------> customer
Truck:      -> trip planning -> driver accepts one or more trips
            -> pickup by delivery staff -> handed to the driver -> loading
            -> drop-off point -> delivery staff ----------------------> customer

Both:       -> Completed / Partially delivered / return / new date
            -> results and returned goods back to the WMS
```

## 6. Delivery order statuses

`New` → `Picked` → `Ready for pickup` → out for delivery → `Completed` or `Partially delivered`

- `New`, `Picked`, `Ready for pickup`, `Completed` and `Partially delivered` are named in the script. [S]
- `Shipped` is named as a **WMS** status set at pickup. [S] Its TMS counterpart is not specified.
- "Picking", "Out for delivery", "Delivering" and "New date" are labels from the video only. [A]
- This is not a full status model: there are no named statuses for returned, rescheduled, cancelled or failed deliveries.

## 7. Data exchanged

The script describes what moves, not how. Interface type, payloads and error handling are not specified. Rows are [S] unless marked.

| Direction | Trigger | Data |
| --- | --- | --- |
| WMS → TMS | Order created | The order: customer, address and delivery date appear on the resulting delivery order |
| WMS → TMS | Orders grouped | Group of each order, which the TMS inherits. Whether the TMS receives groups before or after stock is confirmed is not specified; the video shows after [A] |
| WMS → TMS | Picking done | Picked |
| WMS → TMS | Outbound check confirmed | Ready for pickup |
| TMS → WMS | Pickup complete | Shipment recorded |
| TMS → WMS | Delivery finished | Delivery results; returned goods and quantities [A: quantities] |
| TMS → driver app | Trips sent | One or more trips, number of orders, load size |

Trip planning also needs each stop's latitude and longitude, and the DC's trucks by size and number. [S] Where that data comes from is not specified.

## 8. Worked example (sample data only)

All values are invented for the video. Do not use them as defaults or rules.

- 12 delivery orders, `DO-2041` to `DO-2052`: 3 by motorbike, 9 by truck.
- Trucks at the DC: three 1-ton, two 2-ton, one 5-ton. The TMS recommends using 2 of 6: one 1-ton and one 2-ton.
- Automatic plan: driver 1 (1-ton truck, 70% full) carries `TR-018` with 3 orders. Driver 2 (2-ton truck, 99% full) carries two trips, `TR-019` with 2 orders and `TR-020` with 4 orders.
- The dispatcher moves `DO-2046` from `TR-020` to `TR-018`. Result: driver 1 has 4 orders, 920 kg, 92%; driver 2 has 5 orders in two trips, 1,760 kg, 88%.
- At delivery, `DO-2043` is partially delivered: 2 of 3 boxes accepted, 1 returned to stock.

## 9. Open questions

1. What rule sends an order to motorbike or truck: size, weight, distance, order type?
2. What rule does the WMS use to form groups, and how exactly does regrouping work when stock is short? Does a WMS group limit which orders can share a trip?
3. What does the trip recommendation optimize: fewest trucks, shortest distance, lowest cost, or balanced loads?
4. Is capacity measured by weight, volume, number of boxes, or a mix? Is there a maximum fill level?
5. Do delivery time windows, driver hours or road limits for trucks affect trips?
6. Is a trip's stop the customer's address or the drop-off point? The request groups by location, while the script has trucks deliver to a drop-off point and not to customers. The video maps one stop per order.
7. Can manual changes exceed capacity, or does the system block them?
8. What happens when a driver declines, or goods are missing at pickup or handover?
9. Which statuses cover returns, new delivery dates, failed deliveries and cancellations? Does a rescheduled order go back through trip planning?
10. How is collected cash handed in and reconciled?
11. Is the handover from delivery staff to driver at the warehouse confirmed in the app, and by whom?
12. Is the delivery staff member at the drop-off point the same person who handed the goods to the driver at the warehouse?
13. When one driver carries several trips, does each trip have its own drop-off point and its own delivery staff member?

## 10. Related files

- `source/TMS_demo_script.md`: script of the demo video, scene by scene
- `video-tms/renders/tms-demo-v3.mp4`: the current video (2:44)
- `PROGRESS.md`: how to rebuild the video
