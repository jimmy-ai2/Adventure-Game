def run_game():
    name = input("Type your name: ")
    print(f"\nWelcome {name} to this Adventure!")
    print("Your goal: find the hidden treasure and escape alive.\n")

    answer = input(
        "You are on a dirt road. It has come to an end and you can go left or right.\n"
        "Which way would you like to go? (left/right): "
    ).lower()

    if answer == "left":
        answer = input(
            "\nYou come to a wide river. The current looks strong.\n"
            "You can walk around it or swim across.\n"
            "What do you do? (walk/swim): "
        ).lower()

        if answer == "swim":
            print(
                "\nYou dive in, but the current is stronger than it looks."
                f"\nYou struggle halfway across before losing energy. The river claims you, {name}."
                "\n\n💀 GAME OVER — You drowned."
            )

        elif answer == "walk":
            answer = input(
                "\nYou walk around the river and find a dark cave.\n"
                "A sign reads: 'Treasure inside. Enter at your own risk.'\n"
                "Do you go inside or turn back?\n"
                "What do you do? (enter/turn back): "
            ).lower()

            if answer == "enter":
                answer = input(
                    "\nInside the cave you see two tunnels. One smells of smoke, the other of damp earth.\n"
                    "Which tunnel do you take? (left/right): "
                ).lower()

                if answer == "left":
                    print(
                        "\nThe smoke smell gets stronger. You round a corner and come face to face with a dragon."
                        f"\nIt eyes you lazily and lets out a small puff of flame. That's the end of your adventure, {name}."
                        "\n\n💀 GAME OVER — Roasted by a dragon."
                    )
                elif answer == "right":
                    print(
                        "\nThe tunnel opens into a glittering chamber. Gold coins, jewels, and an old wooden chest fill the room."
                        f"\nYou grab the chest and find a secret exit that leads back to the road."
                        f"\nYou made it out alive and rich, {name}!"
                        "\n\n🏆 YOU WIN — Treasure secured!"
                    )
                else:
                    print(
                        f"\nYou freeze up and the cave entrance collapses behind you. Not your finest moment, {name}.\n\n💀 GAME OVER — Trapped."
                    )

            elif answer == "turn back":
                print(
                    f"\nYou decide the risk isn't worth it and head home, {name}."
                    "\nSafe, but empty-handed. Adventure is for the bold."
                    "\n\n😐 GAME OVER — You survived, but found nothing."
                )
            else:
                print(
                    "\nYou stand at the cave entrance too long and a rockslide makes the decision for you.\n\n💀 GAME OVER — Indecision costs."
                )

        else:
            print(
                "\nYou stand at the riverbank confused. A passing fish judges you silently.\n\n💀 GAME OVER — Invalid choice. You lose."
            )

    elif answer == "right":
        answer = input(
            "\nYou head right and find an old abandoned village."
            "\nIn the center is a well with a rope leading down, and a locked house with a key under the mat.\n"
            "What do you do? (well/house): "
        ).lower()

        if answer == "well":
            answer = input(
                "\nYou climb down the rope into the darkness."
                "\nAt the bottom you find a small boat and a glowing map."
                "\nThe map shows two routes — a fast route through rapids or a slow route through a swamp.\n"
                "Which route? (fast/slow): "
            ).lower()

            if answer == "fast":
                print(
                    "\nThe rapids are brutal. You hold on for dear life but the boat splinters against the rocks."
                    f"\nAt least it was thrilling, {name}."
                    "\n\n💀 GAME OVER — Wrecked in the rapids."
                )
            elif answer == "slow":
                print(
                    "\nThe swamp is eerie and silent. Hours pass."
                    f"\nBut you emerge on the other side to find a sunlit village celebrating a festival."
                    f"\nThe villagers welcome you as a hero from an old prophecy, {name}. You stay forever."
                    "\n\n🏆 YOU WIN — A hero's welcome!"
                )
            else:
                print(
                    "\nYou sit in the boat unable to decide. The map gets wet and dissolves.\n\n💀 GAME OVER — Lost underground."
                )

        elif answer == "house":
            print(
                "\nYou unlock the door. Inside is a dusty room with a table, a candle, and a note."
                f"\nThe note reads: 'Turn back, {name}. This adventure isn't for you.'"
                "\nSpooked, you drop the key and run all the way home."
                "\n\n😐 GAME OVER — You survived, but the note got to you."
            )
        else:
            print(
                "\nYou wander the village aimlessly until nightfall.\n\n💀 GAME OVER — You lose."
            )

    else:
        print(
            f"\nNot a valid direction, {name}. The road offers no third option.\n\n💀 GAME OVER — You lose."
        )


while True:
    run_game()
    again = input("\nWould you like to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing!")
        break
