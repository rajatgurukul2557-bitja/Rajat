
company_info = ("Courier Express", "Contact: 555-1234")

couriers = []

valid_statuses = {"In Transit", "Out for Delivery", "Delivered"}



def main_menu():
    """Displays the main menu options."""
    while True:
        print("\n========== COURIER & DELIVERY TRACKER ==========")
        print("1. Add New Courier")
        print("2. Modify Courier Status")
        print("3. Delete Courier")
        print("4. Search Courier")
        print("5. Display Reports")
        print("6. Exit")
        print("================================================")

        choice = input("Enter your choice (1–6): ")

        if choice == "1":
            add_courier()
        elif choice == "2":
            modify_courier()
        elif choice == "3":
            delete_courier()
        elif choice == "4":
            search_courier()
        elif choice == "5":
            display_reports()
        elif choice == "6":
            print("👋 Exiting Courier Tracker. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice! Please enter a number between 1 and 6.")


def add_courier():
    """Adds a new courier record."""
    print("\n--- Add New Courier ---")
    tracking_id = input("Enter Tracking ID: ")
    sender = input("Enter Sender Name: ")
    recipient = input("Enter Recipient Name: ")
    status = input("Enter Status (In Transit / Out for Delivery / Delivered): ")

    # Validate status
    if status not in valid_statuses:
        print("⚠️ Invalid status! Defaulting to 'In Transit'.")
        status = "In Transit"

    courier = {
        "tracking_id": tracking_id,
        "sender": sender,
        "recipient": recipient,
        "status": status
    }

    couriers.append(courier)
    print("✅ Courier added successfully!")


def modify_courier():
    """Updates the status of an existing courier."""
    print("\n--- Modify Courier ---")
    tracking_id = input("Enter Tracking ID to modify: ")
    for courier in couriers:
        if courier["tracking_id"] == tracking_id:
            print(f"Current Status: {courier['status']}")
            new_status = input("Enter new status: ")
            if new_status in valid_statuses:
                courier["status"] = new_status
                print("✅ Status updated successfully!")
            else:
                print("⚠️ Invalid status! Update cancelled.")
            return
    print("❌ Courier not found.")


def delete_courier():
    """Deletes a courier record."""
    print("\n--- Delete Courier ---")
    tracking_id = input("Enter Tracking ID to delete: ")
    for courier in couriers:
        if courier["tracking_id"] == tracking_id:
            couriers.remove(courier)
            print("🗑️ Courier deleted successfully!")
            return
    print("❌ Courier not found.")


def search_courier():
    """Searches couriers by ID, recipient, or status."""
    print("\n--- Search Courier ---")
    print("1. Search by Tracking ID")
    print("2. Search by Recipient Name")
    print("3. Search by Status")
    choice = input("Enter your choice: ")

    if choice == "1":
        tracking_id = input("Enter Tracking ID: ")
        for courier in couriers:
            if courier["tracking_id"] == tracking_id:
                print("\nCourier Found:")
                print(courier)
                return
        print("❌ Courier not found.")

    elif choice == "2":
        recipient = input("Enter Recipient Name: ").lower()
        found = [c for c in couriers if c["recipient"].lower() == recipient]
        if found:
            print("\nResults:")
            for c in found:
                print(c)
        else:
            print("❌ No couriers found for this recipient.")

    elif choice == "3":
        status = input("Enter Status: ").lower()
        found = [c for c in couriers if c["status"].lower() == status]
        if found:
            print("\nResults:")
            for c in found:
                print(c)
        else:
            print("❌ No couriers found with this status.")
    else:
        print("⚠️ Invalid search option.")


def display_reports():
    """Displays courier summaries and reports."""
    print("\n--- Courier Reports ---")
    total = len(couriers)
    print(f"Total Deliveries: {total}")

    # Status summary
    summary = {}
    for courier in couriers:
        status = courier["status"]
        summary[status] = summary.get(status, 0) + 1

    print("\nStatus Summary:")
    for status, count in summary.items():
        print(f"  {status}: {count}")

    # List of delivered couriers
    print("\nDelivered Couriers:")
    delivered = [c for c in couriers if c["status"] == "Delivered"]
    if delivered:
        for c in delivered:
            print(f"  {c['tracking_id']} - {c['recipient']}")
    else:
        print("  None delivered yet.")

    print(f"\nCompany Info: {company_info[0]}, {company_info[1]}")
    print("---------------------------------------------------")


if __name__ == "__main__":
    print("🚚 Welcome to Courier & Delivery Tracker (Phase 1) 🚚")
    main_menu()
