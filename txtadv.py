import time

commands=["inspect","pick up","talk","touch","inv","help","quit"]
inventory=[]
command_list="These are the valid commands:\ninspect\npick up\ntalk\ntouch\ninv(view inventory)\nquit"
validItems=["rock","bush","bridge","guards","cave"]
rock_responses={
    "inspect":"...It's a rock.",
    "pick up":"You try to pick up the rock. It doesn't move.",
    "talk":"Rocks generally aren't good talking partners, and this one is no exception. You receive no response.",
    "touch":"It feels like a rock."
}

bush_responses={
    "inspect":"Your typical, everyday bush. Nothing special about it.",
    "pick up":"A few branches snap off in your hands, but the bush is still firmly rooted in place.",
    "talk":"Bushes don't talk.",
    "touch":"A sharp branch pokes your finger. It hurts, but thankfully nothing else happens."
}

bridge_responses={
    "inspect":"It's a relatively simple bridge, if a long one. So long, in fact, that you can't see where it leads to. This is totally how the bridge is actually made and not me being too lazy to think about where it leads.",
    "pick up":"The guards aren't letting you anywhere near this bridge. Besides, it's firmly anchored to the ground.",
    "talk":"The guards give you a side-eyed glance as you fruitlessly attempt to make conversation with the bridge.",
    "touch":"You go to touch the bridge, but the guards cross their spears and block you from going any further."
}

guard_responses={
    "inspect":"Two stern-looking guards. They regard you with suspicion.",
    "pick up":"You don't want to touch the guards. Trust me.",
    "talk":"You ask the guards to let you off the island. They don't respond.",
    "touch":"You don't want to touch the guards. Trust me."
}

cave_responses={
    "inspect":"An ominous cave. You think you see a glint of metal under a rock inside.",
    "pick up":"...Are you insane?",
    "talk":"Your voice echoes in the cave for a few seconds. No one responds.",
    "touch":"You move the rock under which you spotted something. Under the rock is a shiny golden key!"
}

obj_to_resp={"rock":rock_responses,"bush":bush_responses,"bridge":bridge_responses,"guards":guard_responses,"cave":cave_responses}

def addToInventory(inv,item):
    inv.append(item)

def removeFromInventory(inv,item):
    inv.remove(item)

def help():
    print(command_list)

def commandCheck(command):
    if command[0]not in commands or command[1] not in validItems:
        return False
    return True

def endgame():
    print("The guards step aside and let you pass. You walk into the fog, happy with yourself.")
    print("THE END")
    exit()

print("Welcome to my text adventure game!")
print("I haven't thought of a title for it yet. It's probably fine.")
print("Anyways...")
print("\n")
print("Enter S to start game")
print("Enter Q to quit")
validStartInput=False
while not validStartInput:
    start=input(">")
    if start.upper().startswith("S"):
        validStartInput=True
    elif start.upper().startswith("Q"):
        exit()

print("\n")
startdialogue="You are standing on an island. There are a few rocks and bushes scattered around, as well as a bridge guarded by two guards and an ominous cave sitting off in the distance. What would you like to do?"
print(startdialogue)
print("Type 'help' to view available commands.")
game_end=False
key_get=False

while not game_end:
    command=input(">").lower().split()
    if len(command)<=1 or not commandCheck(command):
        if command[0]=="help":
            help()
        elif command[0]=="inv":
            print(inventory)
        elif command[0]=="quit":
            exit()
        else:
            print("Invalid command")
    else:
        obj=command[1]
        obj_list=obj_to_resp[obj]
        action=command[0]
        if command[0:2]==["touch", "cave"] and not key_get:
            key_get=True
            addToInventory(inventory,"key")
            print(cave_responses["touch"])
            print("[KEY ADDED TO INVENTORY]")
            cave_responses["inspect"]="It's just a normal cave now."
            cave_responses["touch"]="You touch the rock again, but nothing happens."
        elif "key" in inventory and command[0:2]==["talk", "guards"]:
            game_end=True
            endgame()
        else:
            print(obj_list[action])
