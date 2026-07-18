def bold(text: str) -> str:
    return f"\033[1m{text}\033[0m"

print(bold("You stand in front of a dark cave. The entrance is shrouded in shadows, and a cold breeze wafts out from within. You can hear the faint sound of dripping water echoing from deep inside. Do you dare to enter this pitch-black cave? ENTER or WALK AWAY"))
choice = input().strip().upper()

if choice == "ENTER":
    print(bold("You step into the cave, your eyes adjusting to the darkness inside. The air is moist and damp, and you can hear your steps echoing loudly off of the wet stone floor. CONTINUE or TURN BACK"))
    choice = input().strip().upper()

    if choice == "TURN BACK":
        print(bold("You decide to turn back, feeling a sense of relief as you leave the darkness behind. Turns out you weren't as brave as you thought you were... But maybe it is for the better."))
    elif choice == "CONTINUE":
        print(bold("You venture deeper into the cave, the darkness enveloping you. Suddenly, you hear a low growl echoing through the cavern. You can either SEE WHAT IT IS or RUN."))
        choice = input().strip().upper()

        if choice == "RUN":
            print(bold("You turn and sprint back towards the entrance of the cave, your heart racing as you hear the growl getting louder behind you. You burst out into the sunlight, gasping for breath and feeling a sense of relief as you leave the darkness behind."))
        elif choice == "SEE WHAT IT IS":
            print(bold("You cautiously move forward, your heart pounding in your chest. As you round a corner, you come face to face with a massive, shadowy creature. Its eyes glow in the darkness, and it lets out a deafening roar. You realize that you are not alone in this cave. FLEE or FIGHT"))
            choice = input().strip().upper()

            if choice == "FLEE":
                print(bold("You turn and sprint back towards the entrance of the cave, your heart racing as you hear the creature's roar getting louder behind you. You realize that the entrance of the cave is too far away, and before you can turn around, the creature pounces on you. YOU DIE."))
            elif choice == "FIGHT":
                print(bold("You stand your ground, gripping a stick you found in the cave. The creature lunges at you, but you manage to dodge its attack and counter with a swift strike. The battle is fierce, but you start getting tired. The creature is relentless, but you now he is tired too. You stop fighting and motion to him for a negotiation. NEGOTIATE or use the time he has let his guard down to ATTACK"))
                choice = input().strip().upper()

                if choice == "NEGOTIATE":
                    print(bold("You lower your weapon and use a soothing voice and calm hand motions to communicate with the creature, trying to reason with it. Surprisingly, it seems to understand you and backs away, allowing you to make your way out of the cave. However, as you leave the cave, you see a small opening in the wall. You peek through and see hundreds of priceless jewels and gold coins in a chest. Do you GET THE GOLD without the creature knowing, or do you ASK THE CREATURE about it?"))
                    choice = input().strip().upper()

                    if choice == "GET THE GOLD":
                        print(bold("You quietly sneak over to the chest and grab as much gold and jewels as you can carry. However, as you turn to leave, the creature notices and lets out a deafening roar. It lunges at you, and you realize that you have made a grave mistake. YOU DIE."))
                    elif choice == "ASK THE CREATURE":
                        print(bold("You approach the creature slowly and ask about the treasure. Surprisingly, it seems to understand you and gestures towards the chest, indicating that you can take some of the treasure. You thank the creature and carefully take a small amount of gold and jewels before leaving the cave. You feel a sense of accomplishment as you walk away with your newfound riches. You sell them and get a lot of money as it turns out that those jewels were never seen before and were the first or only of it's kind. You live happily ever after, telling your childred and grandchildren about your adventure in the cave and the mysterious creature that guarded its treasure. YOU SURVIVED!"))
                    else:
                        print(bold("Unrecognized choice. The adventure ends here."))
                elif choice == "ATTACK":
                    print(bold("You seize the opportunity and launch a surprise attack. However, the creature swats your weapon out of your hand and pins you to the ground. You try to retaliate but it delivers the fatal blow. YOU DIE"))
                else:
                    print(bold("Unrecognized choice. The adventure ends here."))
            else:
                print(bold("Unrecognized choice. The adventure ends here."))
        else:
            print(bold("Unrecognized choice. The adventure ends here."))
    else:
        print(bold("Unrecognized choice. The adventure ends here."))
elif choice == "WALK AWAY":
    print(bold("You decide to walk away from the cave, feeling a sense of relief as you leave the darkness behind. The sunlight warms your face as you walk home, leaving the mysterious cave behind."))
else:
    print(bold("Unrecognized choice. The adventure ends here."))