
ASSETS = {
    "chef1_front" : (0, 0, 0, 16, 16),
    "chef1_left" : (0, 16, 0, 16, 16),
    "chef1_back" : (0, 32, 0, 16, 16),
    "chef1_right" : (0, 48, 0, 16, 16),

    "chef2_front" : (0, 0, 16, 16, 16),
    "chef2_left" : (0, 16, 16, 16, 16),
    "chef2_back" : (0, 32, 16, 16, 16),
    "chef2_right" : (0, 48, 16, 16, 16),

    "gazpacho": (0, 0, 32, 16, 16 ),
    "broken_eggs": (0, 16, 32, 16, 16),
    "spanish_omelette": (0, 32, 32, 16, 16),

    "tomato_ws": (0, 0, 48, 16, 16),
    "onion_ws": (0, 16, 48, 16, 16),
    "egg_ws": (0, 32, 48, 16, 16),
    "potato_ws": (0, 48, 48, 16, 16),
    "chorizo_ws": (0, 64, 48, 16, 16),

    "tomato_chopped": (0, 80, 48, 16, 16),
    "onion_chopped": (0, 96, 48, 16, 16),
    "potato_chopped": (0, 112, 48, 16, 16),
    "chorizo_chopped": (0, 128, 48, 16, 16),

    "floor": (0, 0, 64, 16, 16),
    "wall": (0, 16, 64, 16, 16),
    "ws": (0, 32, 64, 16, 16),
    "pass": (0, 48, 64, 16, 16),
    "garbage": (0, 64, 64, 16, 16),
    "sink": (0, 80, 64, 16, 16),
    "chopping_board": (0, 96, 64, 16, 16),
    "blender": (0, 112, 64, 16, 16),
    "blender_gazpacho": (0, 112, 80, 16, 16),
    "blender_gazpacho_off": (0, 128, 80, 16, 16),
    "serve": (0, 128, 64, 16, 16),
    "pan": (0, 144, 64, 16, 16),
    "plates": (0, 160, 64, 16, 16),
    "plate_return": (0, 176, 64, 16, 16),
}

KITCHEN = [
    ["onion_ws", "egg_ws", "chorizo_ws", "ws", "board", "ws", "blender", "ws", "ws", "ws", "ws", "serve"],
    [["floor"] * 12],
    [["floor"] * 12],
    [["floor"] * 12],
    ["wall", "pass", "wall", "pass", "wall", "bin", "wall", "pass", "wall", "sink", "pass", "wall"],
    [["floor"] * 12],
    [["floor"] * 12],
    [["floor"] * 12],
    ["tomato_ws", "potato_ws", "ws", "ws", "ws", "board", "ws", "pan", "plate_return", "ws", "ws"]
]

# add recipes???

# add an order class

# for time take a look into pyxel documentation!!!

#