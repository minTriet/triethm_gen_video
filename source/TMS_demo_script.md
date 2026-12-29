# TMS demo video script

The video follows customer orders from the warehouse to the customer's door in 15 scenes. Spoken lines live in `VO` in `tools/tms_audio.py`.

## Scene 1. A new day at the warehouse

**Visual:** Morning at a modern distribution warehouse with tall racks. A receiver, a picker and a checker walk the aisles. A white truck and delivery motorbikes wait outside the loading door.

**Voiceover:** Every day, a warehouse has to pick, dispatch and deliver a large number of orders. The TMS connects it all in one single flow.

## Scene 2. A new order arrives

**Visual:** A data-entry employee (blue shirt) sits at a computer. A new order appears in the WMS and travels along a line of light to a second screen, the TMS.

**Voiceover:** Orders are created in the warehouse system, the WMS, and sent to the TMS automatically. No retyping needed.

## Scene 3. Grouping by delivery staff

**Visual:** On the WMS screen, scattered orders slide into three groups, one for each delivery staff member. The groups travel along a line of light to the TMS, which shows them as MDO 1, 2 and 3 with the label "Inherited from the WMS".

**Voiceover:** The WMS groups the orders by delivery staff. The TMS creates the delivery orders, and inherits each group as a master delivery order, or MDO.

## Scene 4. Delivery orders and phone preview

**Visual:** The TMS generates delivery orders one by one (customer, address, date, status "New"). The phone of a delivery man in orange lights up with upcoming deliveries.

**Voiceover:** Each delivery order starts as New, with the customer, address and delivery date. Delivery staff can preview them right on their phones.

## Scene 5. Checking and reserving stock

**Visual:** The WMS checks each group and marks it with a green check. One order in group 3 is short: it moves to "Waiting" and leaves its MDO in the TMS. The rest of the group gets its check mark, and the TMS shows "Stock reserved, picking can start".

**Voiceover:** The WMS checks stock for each group, then reserves it. If stock is short, the short order waits for another group. The rest of the group goes ahead.

## Scene 6. Picking

**Visual:** A picker (yellow helmet and vest) pushes a cart, takes boxes from the racks and scans each one. The corner status changes to "Picked".

**Voiceover:** The warehouse picks goods group by group. Once picking is done, the status updates in the TMS right away.

## Scene 7. Checked and ready to ship

**Visual:** A picker and a checker count boxes on a pallet and tap to confirm. The TMS shows "Ready to ship".

**Voiceover:** Goods are counted and confirmed as ready. Dispatchers know exactly which orders can go out.

## Scene 8. Planning the trips

**Visual:** The dispatcher, who looks the same as the data-entry employee, sits at a computer. Orders split into motorbike and truck columns; the motorbike MDO is accepted by delivery staff. Truck orders drop onto a map by latitude and longitude and form three trips. The TMS lists the trucks at the DC, checks weight, volume, delivery windows, driver hours and truck bans, and recommends the lowest-cost plan: 2 of 6 trucks. In Automatic mode driver 1 gets one trip and driver 2 gets two. The dispatcher switches to Manual, drags one order from TR-020 to TR-018 (driver 1: 70% to 92%, driver 2: 99% to 88%), and sends all trips.

**Voiceover:** Motorbike orders skip trip planning. Delivery staff accept them once they are ready to ship. For truck orders, the TMS groups nearby stops into trips, using latitude and longitude. It checks available trucks, capacity, delivery windows and truck bans, then recommends the lowest-cost plan. Accept the plan automatically, or adjust it by hand. One driver can carry several trips, and one click sends them all.

## Scene 9. The driver accepts the trip

**Visual:** The truck driver (gray helmet and vest) stands by the white truck. The phone shows two new trips, the total orders and the total load. The driver taps "Accept trips" and opens the cargo door.

**Voiceover:** Drivers accept trips right in the app, and know exactly how many orders and how much cargo they will carry.

## Scene 10. Pickup at the warehouse

**Visual:** The delivery man counts boxes with a checker and taps "Pickup complete". Small parcels go on the motorbike. He pushes the larger boxes to the truck driver, a different person, who loads them. Both vehicles leave. The WMS shows "Shipped".

**Voiceover:** Delivery staff check and confirm the goods at the warehouse. They hand the truck goods over to the driver. The warehouse system records the shipment at the same moment.

## Scene 11. Delivery by truck, two ways

**Visual:** First way: the truck stops at a drop-off point, the driver unloads, and delivery staff accept the boxes; both sides confirm in the app. Second way: the truck stops at the customer’s shop, and the driver carries the box in and delivers it, with the same steps in the driver app.

**Voiceover:** Trucks can go to a drop-off point, where the driver hands the goods back to delivery staff. Both sides confirm in the app. Or the truck goes straight to the customer, and the driver makes the delivery.

## Scene 12. Delivery to the customer

**Visual:** The delivery man checks in at a shop, hands the boxes to the female owner, takes photos of the paperwork and goods, and collects payment. The phone shows the COD amount, then "Completed". The customer smiles.

**Voiceover:** On arrival, delivery staff check in, hand over the goods, take photos as proof of delivery and confirm the cash collected. The order is complete.

## Scene 13. When a customer accepts only part of an order

**Visual:** The customer keeps two boxes and returns one. The delivery man edits the quantity, selects a reason and confirms. The screen shows "Partially delivered". Three cards show what happens next: the rest of a partial delivery and returned goods go back to stock, and a new delivery date goes back to trip planning.

**Voiceover:** Partial delivery, a return or a new delivery date: every case is recorded on the spot, with a reason.

## Scene 14. Results go back to the warehouse

**Visual:** TMS orders turn green ("Completed") and the results travel by light to the warehouse screen. A receiver (green helmet and vest) scans the returned box and puts it back on the rack. Two cards then show the cash handed in and reconciled.

**Voiceover:** Delivery results are sent back to the warehouse system. Returned goods go back into stock, so inventory matches reality. Cash on delivery is handed in at the warehouse, and reconciled with accounting.

## Scene 15. Closing

**Visual:** The dispatcher sees a result for every order and smiles. Wide shot of the warehouse at sunset as the truck and motorbikes return. "TMS" appears in the center.

**Voiceover:** From the warehouse to the customer's hands, every step is clear in one system. TMS: connecting warehouse, dispatch and delivery.

