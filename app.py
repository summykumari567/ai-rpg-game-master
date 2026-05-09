import json
import random

# Load World Data
with open("world_data.json", "r") as file:
    world = json.load(file)

# Load NPC Memory
with open("npc_memory.json", "r") as file:
    npc_memory = json.load(file)

print("\n🎲 AI RPG Game Master")
print("-" * 50)

player_name = input("\nEnter your hero name: ")

print(f"\n🌍 Welcome {player_name} to {world['world_name']}!")
print(world["intro"])

while True:
    action = input("\nWhat would you like to do? ").lower()

    if action == "exit":
        break

    # Dynamic Story Events
    events = [
        "A mysterious traveler offers you a hidden treasure map.",
        "A dragon shadow appears across the village.",
        "An old wizard asks for your help recovering a magical artifact.",
        "Bandits ambush you near the forest."
    ]

    event = random.choice(events)

    # NPC Memory Update
    npc_memory["last_action"] = action

    with open("npc_memory.json", "w") as file:
        json.dump(npc_memory, file, indent=4)

    print(f"\n📖 Story Event: {event}")
    print(f"🧠 NPCs remember that you chose to '{action}'.")

print("\n✅ Game session saved successfully!")