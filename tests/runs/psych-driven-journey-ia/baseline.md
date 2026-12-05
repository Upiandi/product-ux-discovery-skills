# Laundry Pickup Website: Journey and Information Architecture

## The goal in one line

A busy office worker should be able to book a laundry pickup in under two minutes, and the moment they finish, they should see exactly who is coming and when. That instant, visible confirmation is the whole promise of the service, so the journey is built around making that moment fast to reach and impossible to miss.

## Primary user journey

### Step 1: Landing and reassurance (10 seconds)

The worker arrives, probably on their phone, probably between meetings. The homepage has to answer three questions immediately: Do you pick up from my area? How much does it cost? How fast can I book?

- Hero section with the value proposition as the headline: "Your pickup is confirmed the moment you book it, with the driver and time window visible."
- A postcode or area check right in the hero, so the very first interaction tells them whether the service covers them.
- One clear call to action: "Book a pickup."
- Pricing summary visible without clicking away, because office workers comparing options during a lunch break will not dig through three pages for a price list.

### Step 2: Choose services (30 seconds)

The worker selects what needs washing: wash and fold, dry cleaning, ironing, or a mix.

- Services shown as simple selectable cards with per-kilo or per-item pricing on each card, so there are no surprises later.
- Quantity handled roughly at this stage ("about 5 kg", "3 shirts") with a note that the exact weight is confirmed at pickup. Busy people do not weigh laundry before booking, and asking them to will lose bookings.
- Optional extras kept to a short list: express turnaround, hypoallergenic detergent, separate whites. Too many toggles slows the flow down.

### Step 3: Pick the time window (20 seconds)

This is the step the whole business is built around, so it should feel like the best part of the flow.

- A simple date picker for the next few days, then a short list of time windows (for example 7-9 am, 12-2 pm, 6-9 pm) that suit people who are out at work all day. Early morning and evening windows matter most for this audience.
- Windows that are fully booked are greyed out rather than hidden, so the worker can see demand is real and pick the next option instead of wondering what happened.
- Return delivery window chosen at the same time, with the standard turnaround stated plainly next to it ("back in 48 hours").

### Step 4: Address and access details (30 seconds)

- Address form with an address lookup if possible, plus a free-text field for the details drivers actually need: floor, gate code, concierge, "leave with security."
- A checkbox for "driver can collect from reception/concierge" is worth adding, because many office workers will have the pickup happen at home while they are at work, or at the office itself.
- Option to save the address for next time, tied to a phone number rather than forcing account creation before the first booking.

### Step 5: Review and confirm (15 seconds)

- A single summary screen: services, estimated price, pickup window, return window, address. Everything editable from this screen without going back through the flow.
- One "Confirm booking" button. No upsell screens between the review and the confirmation.

### Step 6: The confirmation moment (the payoff)

This is where the value proposition is delivered, so it should be a full screen, not a small toast message:

- "You're booked" with the pickup date and time window in large type.
- The assigned driver's name and photo, and the vehicle detail if relevant.
- A booking reference, and buttons to add the pickup to their calendar, reschedule, or cancel.
- The same confirmation sent by SMS or WhatsApp as well, because the worker will not keep the browser tab open, and on pickup day the message thread is where they will look.

### Step 7: Pickup day

- A reminder message the evening before or the morning of the pickup.
- A notification when the driver is on the way, with the driver's name repeated so it matches what they saw at booking.
- After collection, a message confirming the laundry was received, with the final weight and the final price if it differs from the estimate, stated before the return, not sprung on them at delivery.

### Step 8: Return and rebooking

- A delivery notification in the same thread, and a simple payment step if payment was not taken at booking.
- One-tap "book the same again" for the next week. For a busy office worker, a repeat booking that takes twenty seconds is the strongest retention feature the site can have.

## Information architecture

### Site structure

- **Home**
  - Hero with area check and booking call to action
  - How it works (three steps: book, we collect, we return)
  - Services and pricing summary
  - Coverage area
  - FAQ
- **Book a pickup** (the booking flow itself, kept as a short linear flow on as few screens as possible)
  - Services
  - Schedule (pickup and return windows)
  - Address
  - Review
  - Confirmation
- **Services and pricing** (full detail page for people who want to compare before booking)
  - Wash and fold
  - Dry cleaning
  - Ironing and pressing
  - Bedding and bulky items
  - Price list and how weighing works
- **How it works** (can live on the homepage for a small site, split out only if it grows)
- **Coverage area** (map or list of neighbourhoods, plus a postcode checker)
- **My bookings** (phone-number based lookup or a light account)
  - Upcoming pickup details, driver and window
  - Reschedule or cancel
  - Past orders and rebook
- **FAQ and contact**
  - What if I miss the driver?
  - What if something is damaged or lost?
  - How is pricing calculated?
  - Contact options, including a chat or phone number for problems on the day

### Navigation

Keep the top navigation short: Services & Pricing, How It Works, Coverage, My Bookings, and a prominent "Book a Pickup" button that is always visible, including as a sticky button on mobile. The booking button is the one thing the navigation exists for; everything else is supporting information.

### Design principles for this audience

- **Mobile first.** Most bookings will happen on a phone, in short gaps in the day. Every step of the flow must be completable one-handed.
- **Few steps, visible progress.** Show a simple progress indicator ("Step 2 of 4") so the worker knows the end is near and does not abandon the flow.
- **No forced account creation before the first booking.** Ask for a phone number at confirmation; offer the account as a convenience afterward.
- **Honest placeholders instead of invented proof.** The business has no reviews yet and no guarantee it can honestly offer, so the site should not carry a testimonial section or badges it cannot back up. Trust has to come from operational clarity instead: real prices, real time windows, a named driver, and clear answers in the FAQ about what happens if something goes wrong. Once the first real customers exist, genuine reviews can be added then.
- **Plain language everywhere.** "We collect Tuesday between 6 and 9 pm" beats marketing phrasing. Office workers skim; write so skimming works.

## A note on the edge cases worth designing for

- **Running late or missed pickup:** the confirmation and reminder messages should include a one-tap reschedule link, because a worker stuck in a meeting is the most predictable failure mode of the whole service.
- **Price uncertainty:** since the final price depends on weight, state the estimate and the per-kilo rate at booking, and confirm the final amount right after collection. Surprises at the door are what kill second bookings.
- **First-time hesitation:** with no reviews to lean on, the FAQ and the clarity of the confirmation screen do the persuading. A small first order should be easy to place, with no minimum that forces commitment.

Done well, the site is basically a machine for producing one feeling: "It is handled, I can see who is coming and when, and I do not have to think about laundry again this week."
