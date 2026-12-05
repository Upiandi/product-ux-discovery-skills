# Framing the Problem: Laundry Pickup Service

## What's happening

You run a laundry pickup service where orders come in through Instagram DM. Last month you took about 120 orders, and roughly 10 pickups were missed or went to the wrong address. That's about 1 in every 12 orders failing, which is high for a service business where reliability is basically the whole product. Customers hand you their clothes and trust you to show up, at the right place, at the right time.

The root issue seems to be this: **your orders live inside a chat thread, and a chat thread is not an order system.**

## Breaking the problem down

A few distinct problems are tangled together here:

**1. The chat is doing a job it wasn't designed for.**
Instagram DMs are a stream of conversation. Messages scroll away, get buried under new chats, and don't have fields for "address," "pickup time," or "done." Your drivers are working from that stream, so a missed pickup usually isn't carelessness. The information was never in a form they could reliably act on.

**2. The record of the order is created too late, by hand.**
You retype every order into a notebook at night. That means during the day, when pickups actually happen, there is no single reliable record anyone can check. The notebook is a backup of the chat, not a source of truth, and it arrives after the mistakes have already happened.

**3. There's no confirmation loop with the customer.**
In a DM flow, the customer says "pickup at 6, my address is..." and then hears nothing structured back. If they typed the wrong address, or you read it wrong, nobody catches it until a driver is standing somewhere nobody expected them.

**4. Errors are public now.**
Two customers complained publicly. For a local service that grows by word of mouth and Instagram presence, visible complaints about reliability hit harder than the operational cost of the missed pickups themselves.

## Why this matters

- Roughly 10 failed pickups a month means roughly 10 customers per month having a story about your service being unreliable.
- Your evening retyping is unpaid admin labor that scales badly. At 120 orders it costs you your nights; at 240 orders it breaks entirely.
- Every fix you bolt onto the chat (pinning messages, a second account, screenshots) will still leave the chat as the source of truth, which is the actual weak point.

## Questions worth answering before building anything

1. Of the ~10 failures, how many were "never saw the order," how many were "wrong address," and how many were "wrong time"? Each cause points to a different fix.
2. Where do addresses come from: typed fresh each order, or do most customers repeat from the same address?
3. What share of orders are repeat customers versus new ones?
4. What do drivers actually look at on the road: the DM thread itself, or something you send them?
5. When a pickup fails, how do you find out: the customer tells you, or you notice?

## A plain statement of the problem

> Orders arrive as free-form chat messages, so there is no reliable, shared, checkable record of who needs a pickup, where, and when, at the moment the work is done. Until an order exists as a record (not a message) that both you, your drivers, and the customer can see and confirm, missed and misdirected pickups will keep happening at roughly the current rate, no matter how careful everyone is.

Whatever you eventually build or adopt should be judged against that statement: does it turn each order into a confirmed record before the driver leaves, or does it just make the chat slightly easier to read?
