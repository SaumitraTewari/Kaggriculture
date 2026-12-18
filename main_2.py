import numpy as np
OBJECT_TYPES = {
    "WHEAT": {
        "yield_type": "one_time",
        "seed_cost": 10,
        "base_market_price": 25,
        "time_to_first_yield_days": 2,
        "time_to_max_yield_days": 4,
        "subsequent_yields": None,
        "max_yield": 6,
        "max_yield_unfertilized": 4,
        "action_cost": 1,
        "yield_per_tile_per_day": 0.80,
    },
    "CARROT": {
        "yield_type": "one_time",
        "seed_cost": 20,
        "base_market_price": 35,
        "time_to_first_yield_days": 2,
        "time_to_max_yield_days": 3,
        "subsequent_yields": None,
        "max_yield": 4,
        "max_yield_unfertilized": 3,
        "action_cost": 1,
        "yield_per_tile_per_day": 0.75,
    },
    "TOMATO": {
        "yield_type": "ongoing",
        "seed_cost": 50,
        "base_market_price": 60,
        "time_to_first_yield_days": 8,
        "time_to_max_yield_days": 11,
        "subsequent_yields": {"interval_days": 1, "count": 4},
        "max_yield": 4,
        "max_yield_unfertilized": None,
        "action_cost": 1,
        "yield_per_tile_per_day": 0.33,
    },
    "STRAWBERRY": {
        "yield_type": "ongoing",
        "seed_cost": 100,
        "base_market_price": 120,
        "time_to_first_yield_days": 10,
        "time_to_max_yield_days": 16,
        "subsequent_yields": {"interval_days": 2, "count": 4},
        "max_yield": 4,
        "max_yield_unfertilized": None,
        "action_cost": 1,
        "yield_per_tile_per_day": 0.24,
    },
    "MELON": {
        "yield_type": "one_time",
        "seed_cost": 80,
        "base_market_price": 250,
        "time_to_first_yield_days": 10,
        "time_to_max_yield_days": 10,
        "subsequent_yields": None,
        "max_yield": 6,
        "max_yield_unfertilized": 6,
        "action_cost": 1,
        "yield_per_tile_per_day": 0.55,
    },
    "GOOSE": {
        "product": "EGG",
        "yield_type": "ongoing_indefinite",
        "seed_cost": 300,
        "base_market_price": 50,
        "time_to_first_yield_days": 4,
        "time_to_max_yield_days": None,
        "subsequent_yields": {"interval_days": 1, "count": None},  # indefinite
        "max_held": 4,
        "action_cost": 2,  # 1 buy/place + 1 build coop
        "yield_per_tile_per_day": 1.00,
        "requires_structure": "COOP",
    },
    "COW": {
        "product": "MILK",
        "yield_type": "ongoing_indefinite",
        "seed_cost": 400,
        "base_market_price": 160,
        "time_to_first_yield_days": 8,
        "time_to_max_yield_days": None,
        "subsequent_yields": {"interval_days": 2, "count": None},
        "max_held": 6,
        "action_cost": 2,
        "yield_per_tile_per_day": 0.50,
        "requires_structure": "PASTURE",
    },
    "SHEEP": {
        "product": "WOOL",
        "yield_type": "ongoing_indefinite",
        "seed_cost": 500,
        "base_market_price": 200,
        "time_to_first_yield_days": 6,
        "time_to_max_yield_days": None,
        "subsequent_yields": {"interval_days": 3, "count": None},
        "max_held": 6,
        "action_cost": 2,
        "yield_per_tile_per_day": 0.33,
        "requires_structure": "PASTURE",
    },
    "FERTILIZER": {
        "yield_type": None,
        "seed_cost": None,
        "base_market_price": None,  # buyable via BUY_PRODUCT, not sold at a fixed base like crops
        "buy_price": 100,
        "time_to_first_yield_days": None,
        "time_to_max_yield_days": None,
        "subsequent_yields": None,
        "max_yield": None,
        "action_cost": 1,
        "yield_per_tile_per_day": None,
        "is_consumable_input": True,
    },
}

def build_task_queue(obs, player):
    farm = obs['farms'][player]
    tiles = farm['tiles']
    tasks = []

    for y, row in enumerate(tiles):
        for x, tile in enumerate(row):
            if tile == 'LOCKED' or tile is None:
                continue

            if isinstance(tile, dict):
                kind = tile.get('kind')
                if kind == 'PLANT' and harvestable(tile, obs['day']) == 'IMMEDIATE':
                    tasks.append({"priority": 0, "pos": (x, y), "action": ["HARVEST"]})
                elif kind == 'PLANT' and not tile.get('watered_today', False):
                    tasks.append({"priority": 1, "pos": (x, y), "action": ["WATER"]})
                elif kind == 'PLANT' and harvestable(tile, obs['day']):
                    tasks.append({"priority": 2, "pos": (x, y), "action": ["HARVEST"]})
                elif kind == 'WEED':
                    tasks.append({"priority": 3, "pos": (x, y), "action": ["DIG"]})
                elif kind in ('COOP', 'PASTURE') and tile.get('animal'):
                    if not tile.get('fed_today', False):
                        tasks.append({"priority": 1, "pos": (x, y), "action": ["FEED"]})
                    elif not tile.get('cared_today', False):
                        tasks.append({"priority": 4, "pos": (x, y), "action": ["CARE"]})
                    if tile.get('fertilizer_available', False):
                        tasks.append({"priority": 5, "pos": (x, y), "action": ["COLLECT_FERTILIZER"]})

    return sorted(tasks, key=lambda t: t["priority"])


def harvestable(tile, current_day):
    age = current_day - tile['planted_day']
    crop_info = OBJECT_TYPES[tile['crop']]
    if crop_info['time_to_max_yield_days'] > 29 - current_day + 1 > crop_info['time_to_first_yield_days']:
        if current_day == 29 :
            return "IMMEDIATE"

    return age >= crop_info['time_to_max_yield_days'] 


def move_toward(curr_pos, target_pos):
    cx, cy = curr_pos
    tx, ty = target_pos
    if cx == tx and cy == ty:
        return None
    if abs(tx - cx) >= abs(ty - cy):
        return ["EAST"] if tx > cx else ["WEST"]
    else:
        return ["SOUTH"] if ty > cy else ["NORTH"]


def nearest_task_for_unit(unit_pos, tasks):

    if not tasks:
        return None
    ux, uy = unit_pos
    return min(tasks, key=lambda t: abs(t["pos"][0]-ux) + abs(t["pos"][1]-uy))


def act_on_task(unit_pos, task):
    
    if unit_pos == task["pos"]:
        return task["action"]
    return move_toward(unit_pos, task["pos"])

def buy_land(tiles,quandrants):

    tile_array = np.asarray(tiles)
    valid_indx = tile_array != 'LOCKED'
    
    tile_array = tile_array[valid_indx]

    condition = np.where((tile_array == None),1,0)

    # return condition
    
    if np.average(condition) <=0.2 and len(quandrants) <= 3:
        return True
    else:
        return False
    

def ROI_maxxer(obs):
    
    CROPS = [i for i in obs['market']['inventory'].keys() if i not in ['MILK','EGG','WOOL','FERTILIZER']]
    
    player = obs['player']
    farm = obs['farms'][player]
    farmer_pos = tuple(farm['farmer'])
    hand_positions = [tuple(h) for h in farm['hands']]
    tiles = farm['tiles']
    private = obs['private']
    my_money = farm['money']
    quadrants = farm['unlocked_quadrants']
    market_orders = []
    shed = private['shed']
    market_price = obs['market']['prices']
    curr_hands = farm['hires_today']

    req_works = 4 - curr_hands
    
    for _ in range(req_works):
        market_orders.append(["HIRE"])

    THRESHOLD = 1.15

    for item, count in shed.items():
        if count > 0 and market_price[item] >= THRESHOLD * OBJECT_TYPES[item]["base_market_price"]:
            market_orders.append(["SELL", item, count])

    for item , count in private['inventories'][0] :
            market_orders.append(["SELL",item,count])

    buy_land_now = buy_land(tiles,quadrants) 
    
    tasks = build_task_queue(obs, player)
    
    units = [farmer_pos] + hand_positions
    assigned_actions = []

    for unit_pos in units:
        task = nearest_task_for_unit(unit_pos, tasks)
        if task:
            action = act_on_task(unit_pos, task)
            tasks.remove(task)   
        else:
            action = None
        assigned_actions.append(action)

    
    quantity = obs['market']['inventory']
    
    ROI_max = 0
    ROI_max_seed_name = None
    ROI_second = 0
    ROI_second_seed_name = None
    

    for seeds in CROPS:
        if not quantity[seeds]:
            continue
        ROI_seed = (OBJECT_TYPES[seeds]['yield_per_tile_per_day'] * market_price[seeds]) / OBJECT_TYPES[seeds]['seed_cost']
        if ROI_seed > ROI_max and 29 - obs['day'] >= OBJECT_TYPES[seeds]['time_to_first_yield_days']:
            ROI_max = ROI_seed
            ROI_max_seed_name = seeds
        if ROI_max > ROI_seed > ROI_second and 29 - obs['day'] >= OBJECT_TYPES[seeds]['time_to_first_yield_days']:
            ROI_second = ROI_seed
            ROI_second_seed_name = seeds

    empty_tiles = [(x, y) for y, row in enumerate(tiles) for x, t in enumerate(row) if t is None]
    seed_already_queued = False  

    for i, unit_pos in enumerate(units):
        if assigned_actions[i] is not None:
            continue  

        action = ["PASS"]
        if ROI_max_seed_name is not None:
            seed_cost = OBJECT_TYPES[ROI_max_seed_name]['seed_cost']
            have_seed =  private['seeds'].get(ROI_max_seed_name, 0) > 0 
            have_secondary = private['seeds'].get(ROI_second_seed_name, 0) > 0
            curr_tile = tiles[unit_pos[1]][unit_pos[0]]

            if curr_tile is None and have_seed:
                action = ["PLANT", ROI_max_seed_name]
            elif (curr_tile is None and not have_seed and my_money >= seed_cost and not seed_already_queued) and have_secondary:
                action = ["PLANT",ROI_second_seed_name]
                market_orders.append(["BUY_SEED", ROI_max_seed_name, 2])
                seed_already_queued = True
            elif (curr_tile is None and not have_seed and my_money >= seed_cost and not seed_already_queued) and not have_secondary:
                            
                market_orders.append(["BUY_SEED", ROI_max_seed_name, 2])
                seed_already_queued = True

            elif curr_tile is not None and empty_tiles:
                nearest = min(empty_tiles, key=lambda p: abs(p[0]-unit_pos[0]) + abs(p[1]-unit_pos[1]))
                empty_tiles.remove(nearest)  
                action = move_toward(unit_pos, nearest)

        assigned_actions[i] = action

    farmer_action = assigned_actions[0] or ["PASS"]
    hand_actions = [a or ["PASS"] for a in assigned_actions[1:]]

    if buy_land_now and len(market_orders) < 10:
        market_orders.append(["BUY_LAND"])

    return {"farmer": farmer_action, "hands": hand_actions, "market": market_orders}