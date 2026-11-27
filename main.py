from typing import List, Set, Dict, Any, Optional


def generate_seating_grid(rows: int, cols: int) -> List[List[Optional[str]]]:
    """
    Initializes a 2D nested list representing the venue seating layout.
    `None` indicates an unoccupied seat.
    """
    if rows <= 0 or cols <= 0:
        raise ValueError("Rows and columns must be positive integers.")
    return [[None for _ in range(cols)] for _ in range(rows)]


def _assign_next_available_seat(
    seating_grid: List[List[Optional[str]]], ticket_id: str
) -> Optional[str]:
    """
    Finds the first empty slot (`None`) in row-major order, assigns the ticket_id,
    and returns a human-readable seat label (e.g., 'Row 1, Seat 2').
    """
    for r_idx, row in enumerate(seating_grid):
        for c_idx, occupant in enumerate(row):
            if occupant is None:
                seating_grid[r_idx][c_idx] = ticket_id
                return f"Row {r_idx + 1}, Seat {c_idx + 1}"
    return None


def validate_and_seat_attendees(
    seating_grid: List[List[Optional[str]]],
    registered_ids: Set[str],
    incoming_tickets: List[str],
) -> Dict[str, Any]:
    """
    Processes gate entries against registered identifiers, prevents duplicate
    check-ins, assigns seats dynamically, and computes remaining capacity.
    """
    valid_registry = set(registered_ids)
    checked_in: Set[str] = set()

    # Sync any pre-assigned seats already inside the nested list
    for row in seating_grid:
        for occupant in row:
            if occupant is not None:
                checked_in.add(occupant)

    entry_logs: List[str] = []
    admitted: List[Dict[str, str]] = []
    duplicate_entries: List[str] = []
    invalid_entries: List[str] = []
    capacity_overflow: List[str] = []

    for ticket in incoming_tickets:
        # 1. Validate against master registration identifiers
        if ticket not in valid_registry:
            invalid_entries.append(ticket)
            entry_logs.append(f"[INVALID]   {ticket} -> Not found in registration records.")
            continue

        # 2. Detect duplicate entry attempts
        if ticket in checked_in:
            duplicate_entries.append(ticket)
            entry_logs.append(f"[DUPLICATE] {ticket} -> Already checked in.")
            continue

        # 3. Assign next open seat if capacity allows
        assigned_seat = _assign_next_available_seat(seating_grid, ticket)
        if assigned_seat is not None:
            checked_in.add(ticket)
            admitted.append({"ticket_id": ticket, "seat": assigned_seat})
            entry_logs.append(f"[ADMITTED]  {ticket} -> Assigned {assigned_seat}.")
        else:
            capacity_overflow.append(ticket)
            entry_logs.append(f"[FULL]      {ticket} -> Valid ticket, but no seats available.")

    total_capacity = sum(len(row) for row in seating_grid)
    available_capacity = sum(row.count(None) for row in seating_grid)
    occupied_capacity = total_capacity - available_capacity

    return {
        "seating_grid": seating_grid,
        "admitted": admitted,
        "duplicate_entries": duplicate_entries,
        "invalid_entries": invalid_entries,
        "capacity_overflow": capacity_overflow,
        "total_capacity": total_capacity,
        "occupied_capacity": occupied_capacity,
        "available_capacity": available_capacity,
        "entry_logs": entry_logs,
    }


def display_seating_chart(seating_grid: List[List[Optional[str]]]) -> None:
    """Prints a formatted visual layout of the nested seating grid."""
    print("\n--- Current Venue Seating Layout ---")
    for r_idx, row in enumerate(seating_grid, start=1):
        formatted_row = " | ".join(seat if seat is not None else " [EMPTY] " for seat in row)
        print(f"Row {r_idx:02d}: {formatted_row}")
    print("-" * 36)


if __name__ == "__main__":
    # 1. Initialize a 2x3 venue layout (6 total seats)
    venue = generate_seating_grid(rows=2, cols=3)

    # Pre-assign a VIP seat to verify pre-existing state handling
    venue[0][0] = "EVT-101"

    # 2. Master set of valid registered ticket IDs
    registered_students = {
        "EVT-101",
        "EVT-102",
        "EVT-103",
        "EVT-104",
        "EVT-105",
        "EVT-106",
        "EVT-107",
    }

    # 3. Stream of ticket scans arriving at the entry gate
    gate_scans = [
        "EVT-102",  # Valid -> Row 1, Seat 2
        "EVT-999",  # Invalid -> Unregistered
        "EVT-101",  # Duplicate -> Already seated at Row 1, Seat 1
        "EVT-103",  # Valid -> Row 1, Seat 3
        "EVT-104",  # Valid -> Row 2, Seat 1
        "EVT-102",  # Duplicate -> Already scanned
        "EVT-105",  # Valid -> Row 2, Seat 2
        "EVT-106",  # Valid -> Row 2, Seat 3 (Venue now full)
        "EVT-107",  # Overflow -> Valid ticket, venue full
    ]

    # 4. Run validation and seating engine
    report = validate_and_seat_attendees(venue, registered_students, gate_scans)

    print("=== GATE ENTRY LOGS ===")
    for log in report["entry_logs"]:
        print(log)

    display_seating_chart(report["seating_grid"])

    print("=== CAPACITY & AUDIT SUMMARY ===")
    print(f"Total Capacity     : {report['total_capacity']}")
    print(f"Occupied Seats     : {report['occupied_capacity']}")
    print(f"Available Capacity : {report['available_capacity']}")
    print(f"Duplicates Caught  : {report['duplicate_entries']}")
    print(f"Invalid Tickets    : {report['invalid_entries']}")
    print(f"Turned Away (Full) : {report['capacity_overflow']}")
