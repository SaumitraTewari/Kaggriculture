import numpy as np

from itertools import islice
parse_list = []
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
VALID_MOVES_DICT = {'NORTH': (1, 0), 'SOUTH': (-1, 0), 'WEST': (0, -1), 'EAST': (0, 1)}
PREV_STATE = [(0,0)]*35
def is_valid(curr,action,tiles):

    next_move = (curr[0] + action[0],curr[1] + action[1])
    if tiles[next_move[0]][next_move[1]] == 'LOCKED' and  next_move[0] not in range(10) and next_move[1] not in range(10) :
        return False
    else:
        return True
def move_toward(curr_pos, target_pos,tiles):
    cx, cy = curr_pos
    tx, ty = target_pos
    curr_tile = tiles[cx][cy]

    if abs(tx - cx) >= abs(ty - cy):
        action = "EAST" if tx > cx else "WEST"
        action_math = VALID_MOVES_DICT[action]
        if action not in PREV_STATE:
            PREV_STATE.append((action_math[0] + cx,action_math[1] + cy))
        return action 
    elif abs(tx - cx) <= abs(ty - cy):
        action = "SOUTH" if ty > cy else "NORTH"
        action_math = VALID_MOVES_DICT[action]
        if action not in PREV_STATE:
                PREV_STATE.append((action_math[0] + cx,action_math[1] + cy))
        return action
    else:
                prob_array = np.random.random_sample(size=(1,4))
        
                for i in range(len(prob_array)):
                    prob_key = VALID_MOVES[i]
                    action = VALID_MOVES_DICT[prob_key]
                    verdict = is_valid(curr_pos,action,tiles)
                    
                    if curr_tile in PREV_STATE:
                        prob_array[i] = -1.0
                    if verdict == False:
                         prob_array[i] = -2.0
                    elif abs((tx + action[0]) + (tx + action[1])) >= abs((tx - cx) + (ty - cy)):
                         prob_array[i] = -5.0
                    else:
                        pass
        
                action_index = np.argmax(prob_array)
                action = VALID_MOVES[action_index]
                action_math = VALID_MOVES_DICT[action]
                if action not in PREV_STATE:
                    PREV_STATE.append((action_math[0] + cx,action_math[1] + cy))
                return action
KEYPOINTS_ORG = [[(0,0),(4,0),(4,3)],[(2,2),(2,1),(3,1),(3,2),(3,3),(3,4),(4,4)],[(0,0),(0,1),(0,4),(1,4),(2,4)],[(1,1),(1,2),(1,3),(2,3),(2,4)]]
KEYPOINTS = KEYPOINTS_ORG
ptr_list_org = [len(i)-1 for i in KEYPOINTS]
ptr_list = ptr_list_org
VALID_MOVES = ['NORTH','SOUTH','WEST','EAST']
PREV_STATE = [(0,0)]*55

def explore(hour,curr,farms,goal,ini,):
                tiles = farms['tiles']
                x , y = curr[0] , curr[1]
                curr_tile = tiles[y][x]
                PREV_STATE[hour] = curr
                if goal == ini:
                       return move_toward(curr,ini,tiles)
            
                if curr_tile is None :
                    return "PLANT"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] == "WEED":
                
                    return "DIG"
                elif hasattr(curr_tile,"kind") and curr_tile['watered_today'] == False:
                
                    return "WATER"
                
                return move_toward(curr,goal,tiles)
def masking_fields(tiles):
    tile_array = np.asarray(tiles)
    valid_indx = tile_array != 'LOCKED'
        
    tile_array = tile_array[valid_indx]
    
    filtered = np.where(tile_array != None,1,0)

    return filtered    
def harvestable(tile, current_day,price):
    age = current_day - tile['planted_day']
    crop_info = OBJECT_TYPES[tile['crop']]
    if age == crop_info['time_to_max_yield_days'] or (current_day == 29 and age >= crop_info['time_to_first_yield_days']) or (price > crop_info['time_to_first_yield_days']*1.25 and  age >= crop_info['time_to_first_yield_days']) :
        if current_day == 29 :
            return "IMMEDIATE"

    return age >= crop_info['time_to_first_yield_days'] + 1

def harvestable_animal(tile,current_day,price):
    age = current_day - tile['placed_day']
    animal_info = OBJECT_TYPES[tile['animal']]
    if tile['yield_units'] == animal_info['max_held'] or (current_day == 29 and age >= animal_info['time_to_first_yield_days']) or (price > animal_info['base_markt_price']*1.25 and age >= animal_info['time_to_first_yield_days']):
        return "IMMEDIATE"
def dist(start,end):

    return int(np.abs(start[0] - end[0]) + np.abs(start[1] - end[1]))
    return age >= animal_info['time_to_first_yield_days'] + 1
def build_task_queue(obs,tiles):
    tasks = []
        
    for y, row in enumerate(tiles):
        for x, tile in enumerate(row):
            if tile == 'LOCKED' or tile is None:
                continue

            if isinstance(tile, dict):
                kind = tile.get('kind')
                if kind == 'PLANT':
                      species = tile['crop']
                else :
                      species = getattr(tile,'animal',None)

                price_list = obs['market']['prices']
                if kind == 'PLANT' and harvestable(tile, obs['day'],price_list[species]) == 'IMMEDIATE':
                    tasks.append({"priority": 0, "pos": (x, y), "action": ["HARVEST"]})
                elif kind == 'PLANT' and not tile.get('watered_today', False) and tile.get('consecutive_unwatered') == 1:
                    tasks.append({"priority": 1, "pos": (x, y), "action": ["WATER"]})
                elif kind == 'PLANT' and harvestable(tile, obs['day'],price_list[species]):
                    tasks.append({"priority": 2, "pos": (x, y), "action": ["HARVEST"]})
                elif kind == 'WEED':
                    tasks.append({"priority": 4, "pos": (x, y), "action": ["DIG"]})
                elif kind == 'PLANT' and not tile.get('watered_today', False) and tile.get('consecutive_unwatered') == 0:
                                    tasks.append({"priority": 6, "pos": (x, y), "action": ["WATER"]})
                elif kind in ('COOP', 'PASTURE') and tile.get('animal'):
                    if harvestable_animal(tile, obs['day'],price_list[species]) == 'IMMEDIATE':
                                    tasks.append({"priority": 0, "pos": (x, y), "action": ["HARVEST"]})
                    if not tile.get('fed_today', False) and tile.get('consecutive_unfed') == 1:
                        tasks.append({"priority": 1, "pos": (x, y), "action": ["FEED"]})
                    elif not tile.get('fed_today', False) and tile.get('consecutive_unfed') == 0:
                                            tasks.append({"priority": 6, "pos": (x, y), "action": ["FEED"]})
                    elif  harvestable_animal(tile, obs['day'],price_list[species]):
                                        tasks.append({"priority": 2, "pos": (x, y), "action": ["HARVEST"]})
                    elif not tile.get('cared_today', False):
                        tasks.append({"priority": 3, "pos": (x, y), "action": ["CARE"]})
                    if tile.get('fertilizer_available', False):
                        tasks.append({"priority": 5, "pos": (x, y), "action": ["COLLECT_FERTILIZER"]})


    return sorted(tasks, key=lambda t: t["priority"])
def coord_flip(arr,quadrant):
    
    if quadrant == 'NW':
        pass
    elif quadrant == 'NE':
        
        return np.stack((9-arr[:,0],arr[:,1]),axis = 1)
    
    elif quadrant == 'SW':
        return np.stack((arr[:,0],9-arr[:,1]),axis = 1)
    else:
        return np.stack((9 - arr[:,1],9 - arr[:,0]),axis = 1)
def buy_resource(money,price_list,curr_day):
    best_seed = ''
    max_ROI_val = 0
    for items in OBJECT_TYPES.keys():
        
        yield_cost = OBJECT_TYPES[items]["yield_per_tile_per_day"] 
        action_cost = OBJECT_TYPES[items]['action_cost'] + 1
        price = price_list[items] if items not in ['COW','GOOSE','SHEEP'] else OBJECT_TYPES[items]['product']
        try:
            
            max_yield_unfertilized = OBJECT_TYPES[items]["max_yield_unfertilized"]
            max_yield = OBJECT_TYPES[items]['max_yield']
            seed_cost = OBJECT_TYPES[items]['seed_cost']
            if money <= 5*seed_cost or seed_cost is None:
                continue
            if max_yield_unfertilized is None:
                max_yield_unfertilized = max_yield

            if 29 - curr_day >= OBJECT_TYPES[items]['time_to_max_yield_days']:
                ROI = price * max_yield_unfertilized/(action_cost*seed_cost)
            
            elif 29 - curr_day <= OBJECT_TYPES[items]['time_to_max_yield_days'] and 29 - curr_day >= OBJECT_TYPES[items]['time_to_first_yield_days']:
                if OBJECT_TYPES[items]['subsequent_yields'] is not None:
                    ROI = price * (29 - curr_day - OBJECT_TYPES[items]['time_to_first_yield_days'])/(max_yield_unfertilized*OBJECT_TYPES[items]['subsequent_yields']['interval_days']*action_cost*seed_cost)
                else :
                    ROI = price * (29 - curr_day - OBJECT_TYPES[items]['time_to_first_yield_days'])/(max_yield_unfertilized*action_cost*seed_cost)

            else :
                continue
            if ROI >= max_ROI_val :
                best_seed = items
            

        except KeyError:    
            continue
            if 29 - curr_day >= OBJECT_TYPES[items]['time_to_first_yield_days']:
                ROI = price * (29 - curr_day - OBJECT_TYPES[items]['time_to_first_yield_days'])//(price_list['WHEAT']*OBJECT_TYPES[items]['subsequent_yields']['interval_days'] * action_cost * seed_cost)
                
            else :
                continue
    # print(best_seed)
    return best_seed
QUAD_LIST = ['NW','NE','SE','SW']
SHED_TILES = {"0" :(4, 4), "1" : (5, 4), "2" : (4, 5), "3" : (5, 5)}
def shuffle_keypoints(next_quad):
    # Declare globals you intend to modify
    global parse_list, ptr_list
    proxy = KEYPOINTS_ORG
    
    if next_quad == 'NE':
        order = [1, 0, 3, 2]
    elif next_quad == 'SE':
        order = [3, 1, 2, 0]
    elif next_quad == 'SW':
        order = [2, 0, 3, 1]
    else:
        order = [0, 1, 2, 3] # Default fallback order if no match
        
    ptr_list = [ptr_list_org[i] for i in order]
    proxy = [KEYPOINTS_ORG[i] for i in order]
    parse_list = [len(proxy[i]) for i in range(4)]
    
    return proxy

LAND_PRICE = [0,1000,2000,4000]
def buy_land(tiles, quadrants, money):
    # Declare globals you intend to modify
    global KEYPOINTS, ptr_list, parse_list
    
    filtered = masking_fields(tiles)
    
    if np.average(filtered) >= 0.75 and len(quadrants) < 3 and money > LAND_PRICE[len(quadrants)] + 500:
        
        # FIX: You MUST call shuffle_keypoints so 'parse_list' gets generated!
        current_quad = QUAD_LIST[len(quadrants)]
        shuffle_keypoints(current_quad) 
        
        # Alternatively, if you want KEYPOINTS_ORG, ensure parse_list is populated manually:
        # parse_list = [len(KEYPOINTS_ORG[i]) for i in range(4)]
        
        ptr_list = ptr_list_org.copy()
        KEYPOINTS = KEYPOINTS_ORG

        key_coords_arr = np.asarray(KEYPOINTS[0] + KEYPOINTS[1] + KEYPOINTS[2] + KEYPOINTS[3])
        res = coord_flip(key_coords_arr, QUAD_LIST[len(quadrants)])
        true_res = [tuple((int(x), int(y))) for [x, y] in res[:, ]]  # type:ignore
        iterator = iter(true_res)
        
        # This will now work because parse_list was created above
        KEYPOINTS = [list(islice(iterator, size)) for size in parse_list]
        return True
    else :
           return False
def find_indices(arr,elem):
    return np.argwhere(arr == elem)
hasattr_vec = np.vectorize(hasattr)
getattr_vec = np.vectorize(getattr)
def nearest_block(tiles,curr_pos,prev_coord):

    tile_array = np.asarray(tiles)
    curr_pos = np.asarray(curr_pos)
    x , y = tile_array.shape[0] , tile_array.shape[1]
    valid_indx = np.arange(0,tile_array.shape[0]*tile_array.shape[1])
    tile_array_cpy = np.asarray(tiles).reshape((100, 1))
    valid_indx = np.resize(valid_indx,(10,10))
    valid_indx = find_indices(valid_indx,valid_indx)
    # return valid_indx.shape,tile_array_cpy.shape
    lock_condn = (tile_array_cpy == 'LOCKED')
    kind_condn = hasattr_vec(tile_array_cpy,'kind') & np.isin(getattr_vec(tile_array_cpy,'kind',None),['PLANT','WEED','PASTURE','COOP'])
    prev_condn = np.isin(valid_indx,prev_coord)
    valid_indx = np.where(lock_condn | kind_condn | prev_condn, np.asarray([np.inf,np.inf]),valid_indx)
    # return valid_indx.shape,valid_indx
    valid_indx = valid_indx - curr_pos
    # return valid_indx
    res = np.abs(valid_indx[:,0]) + np.abs(valid_indx[:,1])
    # return valid_indx
    true_min = int(np.argmin(res))
    # return true_min
    return (true_min // x , true_min % x)
def test_(obs):
        global buy,explore_mode
        
        player = obs['player']
        farm = obs['farms'][player]
        farmer_pos = tuple(farm['farmer'])
        farmer_pos_list = [farmer_pos]
        hand_positions = [tuple(h) for h in farm['hands']]
        tiles = farm['tiles']
        private = obs['private']
        my_money = farm['money']
        seed_stock = private['seeds']
        
        quadrants = farm['unlocked_quadrants']
        market_orders = []
        shed = private['shed']
        market_price = obs['market']['prices']
        curr_hands = farm['hands']
        hour = obs['hour']
        
        day = obs['day']
        crop = buy_resource(my_money,market_price,day) or 'WHEAT'
        curr_workers = 1 + len(curr_hands)

        if day == 0 and hour == 0:
                buy = None
                explore_mode = None


        if hand_positions :
                        curr_locations = farmer_pos_list + hand_positions
                
        else :
                        curr_locations = farmer_pos_list
                        
                        
        assigned_actions = [[]]*curr_workers  #assigned actions for helpers and farmer
        THRESHOLD = 1.15
        for item , count in shed.items():
                try:
                        if count > 0 and (market_price[item] >= THRESHOLD * OBJECT_TYPES[item]["base_market_price"] or  day == 29 or  count > 25):
                                market_orders.append(["SELL",item,min(count,10)])
                except KeyError :
                        continue
                except TypeError:
                        continue
        
        if hour == 23:
                buy = buy_land(tiles,quadrants,my_money)
                explore_mode = buy
                if buy and crop != None :
                                market_orders.append(["BUY_LAND"]) 
                                market_orders.append(["BUY_SEED",'MELON',min(my_money//OBJECT_TYPES[crop]['seed_cost'],5)])
                                market_orders.append(["BUY_SEED",'WHEAT',min(my_money//OBJECT_TYPES[crop]['seed_cost'],15)])

                                
                                
        prev_coord = [(None,None)]*curr_workers
        if day == 0 or  explore_mode:
               
                req_works = min(4 - curr_workers,8)
                for _ in range(req_works):
                
                        market_orders.append(["HIRE"])
                 
                
                if hour == 0 and day == 0 :
                        market_orders.append(["BUY_SEED",'MELON',min(my_money//OBJECT_TYPES[crop]['seed_cost'],5)])
                        market_orders.append(["BUY_SEED",'CARROT',min(my_money//OBJECT_TYPES[crop]['seed_cost'],15)])

                
                actions_list = [[]]*4
                
                # print(curr_hands,curr_workers)
                # the assigned actions are executed in sequence like farmers will be performed first and then the workers(which are also internally sequenced based on hiring order)
                for i in range(curr_workers):
                        
                        if curr_locations[i] == KEYPOINTS[i][ptr_list[i]] and ptr_list[i] > 0:
                                ptr_list[i]  = ptr_list[i] - 1

                        # print(f"Post to if statement {hour}")
                        # if i == 2:
                                
                                # print(f"FOR THE {i}TH AGENT THE NEXT KEYPOINT IS THIS {KEYPOINTS[i][ptr_list[i]]} POINT AND THE CURRENT LOCATION IS {curr_locations[i]} in the {hour}th HOUR")
        
                        assigned_actions[i] = [explore(hour,curr_locations[i],farm,KEYPOINTS[i][ptr_list[i]],KEYPOINTS[i][-1])]   
                        actions_list[i] = [curr_locations[i],assigned_actions[i]]
                        
                        if actions_list[i] in actions_list[:i]:
                                if actions_list[i][1] == ['PLANT']:
                                        near_block = nearest_block(tiles,curr_locations[i],prev_coord)
                                        assigned_actions[i] = [move_toward(curr_locations[i],near_block,tiles)]
                                        actions_list[i][1] = assigned_actions[i]
                                elif actions_list[i][1] == ['DIG']:
                                        near_block = nearest_block(tiles,curr_locations[i],prev_coord)
                                        assigned_actions[i] = [move_toward(curr_locations[i],near_block,tiles)]
                                        actions_list[i][1] = assigned_actions[i]
                                elif actions_list[i][1] == ['WATER']:
                                        near_block = nearest_block(tiles,curr_locations[i],prev_coord)
                                        assigned_actions[i] = [move_toward(curr_locations[i],near_block,tiles)]
                                        actions_list[i][1] = assigned_actions[i]
                                else:
                                        pass
                        if day == 0:
                                crop = 'MELON' if seed_stock['MELON'] > 0 else 'CARROT' 
                        else :
                                crop = 'MELON' if seed_stock['MELON'] > 0 else 'WHEAT'                                               
                        if assigned_actions[i] == ['PLANT']:
                                assigned_actions[i] = ['PLANT',crop]          

        else:               

                req_works = min(3 * len(quadrants) - len(curr_hands) ,8)
                
                for _ in range(req_works):
                                market_orders.append(["HIRE"])

                tasks = build_task_queue(obs,tiles)
                
                if private['seeds'][crop] <= 7 and crop != '':
                        market_orders.append(["BUY_SEED",crop,min(my_money//OBJECT_TYPES[crop]['seed_cost'],4)]) 
                
                
                for i in range(curr_workers):
                        curr_bloc = tiles[curr_locations[i][0]][curr_locations[i][1]]
                        
                        if tasks:
                                # if day == 1:
                                                
                                        # print(f"The if block is excuting for day {day} and the len(tasks) is {len(tasks)} for hour {hour}")

                                
                                nearest = min(tasks,key = lambda t : dist(curr_locations[i],t['pos'])) 
                                
                                if hasattr(curr_bloc,'kind') and getattr(curr_bloc,'kind',None) == 'PLANT' and not getattr(curr_bloc,'watered_today',False) and 24 - hour >= dist(curr_locations[i],nearest['pos']):
                                        assigned_actions[i] = ['WATER']
                                        prev_coord[i] =  curr_locations[i]      
                                elif hasattr(curr_bloc,'kind') and getattr(curr_bloc,'kind',None) in ['PASTURE','COOP'] and curr_bloc['animal'] is not None and not getattr(curr_bloc,'cared_today',False) and 24 - hour >= dist(curr_locations[i],nearest['pos']) :
                                        assigned_actions[i] = ['CARE']
                                        prev_coord[i] = curr_locations[i]

                                else:
                                        
                                        if curr_locations[i] == nearest['pos'] :
                                               
                                                assigned_actions[i] = nearest['action']
                                                prev_coord[i] = nearest['pos']
                                        else :
                                               
                                                assigned_actions[i] = [move_toward(curr_locations[i],nearest['pos'],tiles)]
                                                prev_coord[i] =  (curr_locations[i][0] + VALID_MOVES_DICT[assigned_actions[i][0]][0],curr_locations[i][1] + VALID_MOVES_DICT[assigned_actions[i][0]][1]) 
                                        tasks.remove(nearest) 
                                                 
                                
                        if assigned_actions[i] == [] :
                                
                                        nearest = nearest_block(tiles,curr_locations[i],prev_coord)
                                        
                                        # if day == 16 and hour == 15:
                                                # print(curr_locations,nearest)
                                        
                                        if curr_locations[i] == nearest :
                                                
                                                
                                                assigned_actions[i] = ['PLANT',crop]
                                        else :

                                                assigned_actions[i] = [move_toward(curr_locations[i],nearest,tiles)]
                                        prev_coord[i] = nearest
                        # if day == 1:
                                # print(assigned_actions , [index for index in range(len(assigned_actions)) if assigned_actions[index] == []] )
                       
                
                   
        farmer_action = assigned_actions[0] or ["PASS"]
                                
        hand_actions = [a or ["PASS"] for a in assigned_actions[1:]]

        
        return {"farmer":farmer_action,"hands":hand_actions,"market":market_orders}

    


