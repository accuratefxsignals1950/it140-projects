"""Project Two starter for the student's text-based adventure game."""

# Student Name:Carl Brock

def show_instructions():
def show_instructions():
    print("THE LAST SIGNAL")
    print("You are trapped aboard an abandoned research station.")
    print("Collect all 6 items before entering the Command Center.")
    print("Beware of The Warden!")
    print("Move commands: go north, go south, go east, go west")
    print("To collect an item, type: get item name")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    # TODO: Show the current room.
    # TODO: Show the current inventory.
    # TODO: Show the current-room item when one is available.
    pass


def main():
    """Run the main gameplay loop."""
    # TODO: Create the full room/item dictionary from your Project One map.

    # TODO: Set the player's starting room.

    # TODO: Create the player's inventory.

    # TODO: Call the instruction function at the appropriate time.

    # TODO: Create the gameplay loop.
    # Within the loop:
    #   - Show player status.
    #   - Prompt for the player's next command.
    #   - Handle valid movement commands.
    #   - Handle valid get-item commands.
    #   - Validate invalid commands.
    #   - Update room/inventory state when appropriate.
    #   - Detect and display the required winning outcome.
    #   - Detect and display the required losing outcome.
    #   - End the loop when the player has won or lost.
    pass


if __name__ == "__main__":
    main()
