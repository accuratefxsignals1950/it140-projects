"""Project Two starter for the student's text-based adventure game."""

# Student Name: Carl Brock

def show_instructions():
    print("THE LAST SIGNAL")
    print("You are trapped aboard an abandoned research station.")
    print("Collect all 6 items before entering the Command Center.")
    print("Beware of The Warden!")
    print("Move commands: go north, go south, go east, go west")
    print("To collect an item, type: get item name")


def show_status(current_room, inventory, rooms):
    print("\n---------------------------")
    print("You are in the", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see:", rooms[current_room]["item"])

    print("---------------------------")


def main():
    """Run the main gameplay loop."""
    # Dictionary connecting all rooms and their items
    rooms = {
        "Docking Bay": {
            "north": "Cargo Hold",
            "east": "Medical Bay",
            "south": "Research Lab"
        },
        "Cargo Hold": {
            "south": "Docking Bay",
            "east": "Engine Room",
            "item": "Oxygen Tank"
        },
        "Engine Room": {
            "west": "Cargo Hold",
            "east": "Observatory",
            "south": "Medical Bay",
            "item": "Power Core"
        },
        "Observatory": {
            "west": "Engine Room",
            "south": "Crew Quarters",
            "item": "Star Chart"
        },
        "Medical Bay": {
            "north": "Engine Room",
            "west": "Docking Bay",
            "east": "Crew Quarters",
            "south": "Command Center",
            "item": "Med Kit"
        },
        "Crew Quarters": {
            "north": "Observatory",
            "west": "Medical Bay",
            "item": "Access Card"
        },
        "Research Lab": {
            "north": "Docking Bay",
            "east": "Command Center",
            "item": "Antidote"
        },
        "Command Center": {
            "north": "Medical Bay",
            "west": "Research Lab"
        }
    }
    current_room = "Docking Bay"
    inventory = [    rooms = {
        "Docking Bay": {
            "north": "Cargo Hold",
            "east": "Medical Bay",
            "south": "Research Lab"
        },
        "Cargo Hold": {
            "south": "Docking Bay",
            "east": "Engine Room",
            "item": "Oxygen Tank"
        },
        "Engine Room": {
            "west": "Cargo Hold",
            "east": "Observatory",
            "south": "Medical Bay",
            "item": "Power Core"
        },
        "Observatory": {
            "west": "Engine Room",
            "south": "Crew Quarters",
            "item": "Star Chart"
        },
        "Medical Bay": {
            "north": "Engine Room",
            "west": "Docking Bay",
            "east": "Crew Quarters",
            "south": "Command Center",
            "item": "Med Kit"
        },
        "Crew Quarters": {
            "north": "Observatory",
            "west": "Medical Bay",
            "item": "Access Card"
        },
        "Research Lab": {
            "north": "Docking Bay",
            "east": "Command Center",
            "item": "Antidote"
        },
        "Command Center": {
            "north": "Medical Bay",
            "west": "Research Lab"
        }
    }]
    # TODO: Create the player's inventory.

    show_instructions()

    # Main gameplay loop
    while True:
        show_status(current_room, inventory, rooms)

        command = input("Enter your move: ").strip().lower()

        # Check whether the player entered the villain's room
        if command.startswith("go "):
            direction = command[3:]

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]

                if current_room == "Command Center":
                    if len(inventory) == 6:
                        print("\nCongratulations! You collected all six items!")
                        print("You defeated The Warden and sent the distress signal!")
                    else:
                        print("\nThe Warden has caught you!")
                        print("GAME OVER!")
                    break
            else:
                print("You cannot go that way. Try another direction.")

        # Check whether the player wants to collect an item
        elif command.startswith("get "):
            requested_item = command[4:].strip()

            if requested_item in [item.lower() for item in inventory]:
                print("You already have that item.")

            elif "item" in rooms[current_room]:
                current_item = rooms[current_room]["item"]

                if requested_item == current_item.lower():
                    inventory.append(current_item)
                    del rooms[current_room]["item"]
                    print(current_item, "has been added to your inventory!")
                else:
                    print("There is no such item in this room.")
            else:
                print("There is no item in this room.")

        else:
            print("Invalid command. Try 'go north' or 'get item name'.")

    print("Thanks for playing The Last Signal!")
   
    # Main gameplay loop
    while True:
        show_status(current_room, inventory, rooms)

        command = input("Enter your move: ").strip().lower()

        # Handle movement
        if command.startswith("go "):
            direction = command[3:]

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]

                if current_room == "Command Center":
                    if len(inventory) == 6:
                        print("You collected all six items!")
                        print("You defeated The Warden! YOU WIN!")
                    else:
                        print("The Warden caught you!")
                        print("GAME OVER!")
                    break
            else:
                print("You cannot go that way.")

        # Handle collecting items
        elif command.startswith("get "):
            requested_item = command[4:].strip()

            if "item" in rooms[current_room]:
                current_item = rooms[current_room]["item"]

                if requested_item == current_item.lower():
                    inventory.append(current_item)
                    del rooms[current_room]["item"]
                    print(current_item, "added to your inventory!")
                else:
                    print("That item is not in this room.")
            else:
                print("There is no item in this room.")

        # Handle invalid commands
        else:
            print("Invalid command. Try 'go north' or 'get oxygen tank'.")

    print("Thanks for playing The Last Signal!")


if __name__ == "__main__":
    main()
