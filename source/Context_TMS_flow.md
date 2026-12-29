# TMS flow: context for agents

Read this file to understand the order-to-delivery flow between the warehouse system and the TMS. It needs no other file.

**How to read the labels**

- **[S]** Stated by the product owner, in the demo script or in the later request about trip grouping. Treat as fact.
- **[A]** Assumed while making the demo video. Not confirmed. Ask the product owner before building on it.

Anything not covered here is unknown. See "Open questions" rather than guessing.

## 1. Summary

A warehouse picks, dispatches and delivers many orders every day. Two systems share the work:

- **WMS** (warehouse management system): owns orders at creation, stock, picking, outbound checks and inventory. [S]
- **TMS** (transport management system): owns delivery orders, order groups, trips, driver and delivery apps, and delivery results. [S]

One flow connects them: order in the WMS → delivery order in the TMS → stock reserved and picked in the WMS → trip planned in the TMS → goods delivered → result and returns back in the WMS. [S]

## 2. Terms

| Term | Meaning |
| --- | --- |
| Order | Customer order created in the WMS. Shown as `SO-xxxx` in the video [A: number format] |
| Delivery order (DO) | Created by the TMS, one per order [S]. Shown as `DO-xxxx` [A: number format] |
| Group | Set of delivery orders the TMS sends to the WMS for stock reservation and picking [S] |
| Trip | Set of truck delivery orders assigned to one truck and driver [S]. Shown as `TR-xxx` [A: number format] |
| DC | Distribution center: the warehouse that has the trucks |
| Drop-off point | Place in the city where the truck driver hands goods to delivery staff [S] |
| COD | Cash on delivery, collected by delivery staff [S] |

**Group and trip are different things.** A group is made before picking, to reserve stock. A trip is made after goods are ready, to load a truck. How the two relate is not specified.

## 3. Roles

| Role | Uses | Does |
| --- | --- | --- |
| Warehouse admin | WMS | Creates orders. The script shows an employee at the WMS screen as an order appears [S]; the role name is [A] |
| Warehouse staff | WMS, handheld scanner | Pick, count, confirm ready, hand over at pickup, restock returns [S] |
| Dispatcher | TMS | Plans trips, adjusts them, sends them to drivers [S] |
| Truck driver | TMS app | Accepts trips, drives to the drop-off point, hands goods over [S] |
| Delivery staff | TMS app | Pick up goods, or accept them at a drop-off point; deliver, take photos, collect cash, record exceptions [S] |
| Customer | none | Receives goods, pays, may accept only part or return goods [S] |

## 4. Main flow

### Step 1. Order created
- Orders are created in the WMS and sent to the TMS automatically, with no retyping. [S]

### Step 2. Delivery order created
- The TMS creates a delivery order for each order, with customer name, address, delivery date and status **New**. [S]
- Delivery staff can preview upcoming deliveries on their phones. [S]

### Step 3. Grouping and stock reservation
- The TMS groups delivery orders and sends the groups to the WMS to reserve stock. [S]
- Enough stock: the group is confirmed. [S]
- Short stock: the group returns to the TMS, is regrouped to fit, and is then confirmed. [S]
- How regrouping works: the order that cannot be filled moves to a "Next group" and the rest of its group goes ahead. [A]
- The rule for forming these groups is not specified. The location rule in step 6 was given for trips, not for these groups.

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
7. **Send.** One click sends each trip to its driver. [S]

### Step 7. Driver accepts the trip
- The driver sees the number of orders and the load size, and taps **Accept trip** in the app. [S]
- What happens if a driver declines is not specified.

### Step 8. Pickup at the warehouse
- Delivery staff count the goods with warehouse staff and tap **Pickup complete**. [S]
- Small parcels go on motorbikes, larger boxes on the truck. [S]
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
Truck:      -> trip planning -> driver accepts -> pickup and loading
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
| TMS → WMS | Groups formed or regrouped | Groups, for stock reservation |
| WMS → TMS | Stock checked | Reserved, or short |
| WMS → TMS | Picking done | Picked |
| WMS → TMS | Outbound check confirmed | Ready for pickup |
| TMS → WMS | Pickup complete | Shipment recorded |
| TMS → WMS | Delivery finished | Delivery results; returned goods and quantities [A: quantities] |
| TMS → driver app | Trip sent | Trip, number of orders, load size |

Trip planning also needs each stop's latitude and longitude, and the DC's trucks by size and number. [S] Where that data comes from is not specified.

## 8. Worked example (sample data only)

All values are invented for the video. Do not use them as defaults or rules.

- 12 delivery orders, `DO-2041` to `DO-2052`: 3 by motorbike, 9 by truck.
- Trucks at the DC: three 1-ton, two 2-ton, one 5-ton. The TMS recommends using 2 of 6: one 1-ton and one 2-ton.
- Automatic plan: `TR-018` (1-ton) has 3 orders at 70%; `TR-019` (2-ton) has 6 orders at 99%.
- The dispatcher moves `DO-2046` to `TR-018`. Result: `TR-018` has 4 orders, 920 kg, 92%; `TR-019` has 5 orders, 88%.
- At delivery, `DO-2043` is partially delivered: 2 of 3 boxes accepted, 1 returned to stock.

## 9. Open questions

1. What rule sends an order to motorbike or truck: size, weight, distance, order type?
2. What rule forms the groups in step 3, and how exactly does regrouping work when stock is short?
3. What does the trip recommendation optimize: fewest trucks, shortest distance, lowest cost, or balanced loads?
4. Is capacity measured by weight, volume, number of boxes, or a mix? Is there a maximum fill level?
5. Do delivery time windows, driver hours or road limits for trucks affect trips?
6. Is a trip's stop the customer's address or the drop-off point? The request groups by location, while the script has trucks deliver to a drop-off point and not to customers. The video maps one stop per order.
7. Can manual changes exceed capacity, or does the system block them?
8. What happens when a driver declines, or goods are missing at pickup or handover?
9. Which statuses cover returns, new delivery dates, failed deliveries and cancellations? Does a rescheduled order go back through trip planning?
10. How is collected cash handed in and reconciled?

## 10. Related files

- `source/TMS_demo_script.md`: script of the demo video, scene by scene
- `video-tms/renders/tms-demo-v2.mp4`: the current video (2:37)
- `PROGRESS.md`: how to rebuild the video
