# Campus-Event-Seating-and-Entry-Validation
# Campus Event Seating and Entry Validation

A Python module for managing campus event gate check-ins. It models venue seating using 2D nested lists, authenticates incoming tickets against registered attendee identifiers, prevents duplicate check-ins, and tracks real-time seating availability.

## Features

- **Nested-List Seating Grid:** Represents auditorium or hall rows and columns as a 2D list (`List[List[Optional[str]]]`), supporting both empty initialization and pre-reserved seats.
- **Registration Verification:** Performs $O(1)$ lookups against a master `set` of registered ticket identifiers to reject unauthorized entries.
- **Duplicate Entry Detection:** Tracks checked-in attendees (including pre-seated VIPs) to flag repeat scans immediately.
- **Capacity & Overflow Reporting:** Dynamically assigns the next open seat in row-major order and reports total, occupied, and remaining capacity alongside overflow alerts when full.

## Project Structure

```text
campus-event-seating/
├── event_seating.py   # Core seating, validation logic, and CLI demo
└── README.md          # Documentation and usage guide
```

## Requirements

- Python 3.8 or higher (uses only the Python standard library; no third-party dependencies required).

## Quick Start

1. Clone or download the files into a local directory.
2. Run the built-in demonstration:

```bash
python event_seating.py
```

### Sample Output

```text
=== GATE ENTRY LOGS ===
[ADMITTED]  EVT-102 -> Assigned Row 1, Seat 2.
[INVALID]   EVT-999 -> Not found in registration records.
[DUPLICATE] EVT-101 -> Already checked in.
[ADMITTED]  EVT-103 -> Assigned Row 1, Seat 3.
[ADMITTED]  EVT-104 -> Assigned Row 2, Seat 1.
[DUPLICATE] EVT-102 -> Already checked in.
[ADMITTED]  EVT-105 -> Assigned Row 2, Seat 2.
[ADMITTED]  EVT-106 -> Assigned Row 2, Seat 3.
[FULL]      EVT-107 -> Valid ticket, but no seats available.

--- Current Venue Seating Layout ---
Row 01: EVT-101 | EVT-102 | EVT-103
Row 02: EVT-104 | EVT-105 | EVT-106
------------------------------------
=== CAPACITY & AUDIT SUMMARY ===
Total Capacity     : 6
Occupied Seats     : 6
Available Capacity : 0
Duplicates Caught  : ['EVT-101', 'EVT-102']
Invalid Tickets    : ['EVT-999']
Turned Away (Full) : ['EVT-107']
```

## API Reference

### `generate_seating_grid(rows: int, cols: int) -> List[List[Optional[str]]]`
Creates a `rows × cols` nested list initialized with `None` for every open seat.

### `validate_and_seat_attendees(seating_grid, registered_ids, incoming_tickets) -> Dict[str, Any]`
Processes a sequence of incoming ticket scans and returns a summary dictionary containing:
- `seating_grid`: Updated 2D list with assigned ticket IDs.
- `admitted`: List of dicts mapping admitted `ticket_id` values to their `seat` location.
- `duplicate_entries`: List of ticket IDs scanned more than once.
- `invalid_entries`: List of unregistered ticket IDs.
- `capacity_overflow`: List of valid ticket IDs that arrived after the venue reached full capacity.
- `total_capacity`, `occupied_capacity`, `available_capacity`: Integer seat counts.
- `entry_logs`: Chronological audit log strings for every gate scan.
