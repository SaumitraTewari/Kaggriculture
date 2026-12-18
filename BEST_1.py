#!/usr/bin/env python
# coding: utf-8

# In[1]:


from kaggle_environments import make , evaluate, utils
from IPython.display import display , HTML


# In[2]:


from typing import overload


# In[3]:




# In[4]:


prod_dict = {"MILK":"COW","WOOL":"SHEEP","EGG":"GOOSE"}


# In[5]:





# In[6]:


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


# In[7]:


import numpy as np
from scipy.spatial.distance import cdist





# 0-based indexing
# pos in [col,row]


# In[9]:


VALID_MOVES_DICT = {'NORTH': (1, 0), 'SOUTH': (-1, 0), 'WEST': (0, -1), 'EAST': (0, 1)}


# In[10]:


def is_valid(curr,action,tiles):

    next_move = (curr[0] + action[0],curr[1] + action[1])
    if tiles[next_move[0]][next_move[1]] == 'LOCKED' and  next_move[0] not in range(10) and next_move[1] not in range(10) :
        return False
    else:
        return True


# In[11]:


def move_toward(curr_pos, target_pos,tiles):
    cx, cy = curr_pos
    tx, ty = target_pos

    curr_tile = tiles[cx][cy]

    if abs(tx - cx) >= abs(ty - cy):
        action = "SOUTH" if tx > cx else "NORTH"
        action_math = VALID_MOVES_DICT[action]

        return action 
    elif abs(tx - cx) <= abs(ty - cy):
        action = "EAST" if ty > cy else "WEST"
        action_math = VALID_MOVES_DICT[action]

        return action
    else:
                prob_array = np.random.random_sample(size=(1,4))

                for i in range(len(prob_array)):
                    prob_key = VALID_MOVES[i]
                    action = VALID_MOVES_DICT[prob_key]
                    verdict = is_valid(curr_pos,action,tiles)


                    if verdict == False:
                         prob_array[i] = -2.0
                    elif abs((tx + action[0]) + (ty + action[1])) >= abs((tx - cx) + (ty - cy)):
                         prob_array[i] = -5.0
                    else:
                        pass

                action_index = np.argmax(prob_array)
                action = VALID_MOVES[action_index]
                action_math = VALID_MOVES_DICT[action]
                end_location = (curr_pos[0] + action_math[0] , curr_pos[1] + action_math[1])

                return action



# In[12]:


KEYPOINTS_ORG = [
    [(0,0), (0,4), (3,4)],
    [(2,2), (1,2), (1,3), (2,3), (3,3), (4,3), (4,4)],
    [(0,0), (1,0), (4,0), (4,1), (4,2)]
]

ptr_list_org = [len(i) - 1 for i in KEYPOINTS_ORG]


# In[13]:


KEYPOINTS = KEYPOINTS_ORG.copy( )
ptr_list = ptr_list_org.copy()


# In[14]:


VALID_MOVES = ['NORTH','SOUTH','WEST','EAST']
SHED_TILES = {"0" :(4, 4), "1" : (5, 4), "2" : (4, 5), "3" : (5, 5)}
SHED_TILE_LIST = list(SHED_TILES.values())

def explore(hour,curr,farms,goal,inventories,worker,shed,day):

                tiles = farms['tiles'] 
                x , y = curr[0] , curr[1]
                curr_tile = tiles[x][y]

                if day == 0 and hour == 0:
                    return "PASS"
                if day == 0 and tuple(curr) in SHED_TILE_LIST  and worker == 0 and shed['COW'] > 0:
                    return ["PICKUP","COW",shed['COW']]
                elif day == 0 and tuple(curr) in SHED_TILE_LIST and worker == 1 and shed['GOOSE'] > 0:
                    return ["PICKUP","GOOSE",shed['GOOSE']]
                elif day == 0 and tuple(curr) in SHED_TILE_LIST and worker == 1  and shed['SHEEP'] > 0:
                    return ["PICKUP","SHEEP",shed['SHEEP']]
                elif day == 0 and tuple(curr) in SHED_TILE_LIST and  worker in [0,1] and 'WHEAT' not in inventories[worker].keys() :
                    count = 0
                    for animal in ['GOOSE','COW','SHEEP']:
                         if animal in inventories[worker].keys():
                            count += inventories[worker][animal]
                    return ["PICKUP","WHEAT",count]    
                elif curr_tile is None and 'GOOSE' in inventories[worker].keys() and inventories[worker]['GOOSE'] > 0:
                    return "BUILD_COOP"  
                elif curr_tile is None and 'SHEEP' in inventories[worker].keys() and inventories[worker]['SHEEP'] > 0:
                    return "BUILD_PASTURE"  
                elif curr_tile is None and 'COW' in inventories[worker].keys() and inventories[worker]['COW'] > 0:
                    return "BUILD_PASTURE"  
                elif curr_tile is None:
                    return "PLANT" 
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] in ['PASTURE'] and 'animal' not in curr_tile.keys() and 'COW' in inventories[worker].keys() and inventories[worker]['COW'] > 0 :
                    return "PLACE","COW"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] in ['COOP'] and 'animal' not in curr_tile.keys() and 'GOOSE' in inventories[worker].keys() and inventories[worker]['GOOSE'] > 0 :
                    return "PLACE","GOOSE"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] in ['PASTURE'] and 'animal' not in curr_tile.keys() and 'SHEEP' in inventories[worker].keys() and inventories[worker]['SHEEP'] > 0 :
                    return "PLACE","SHEEP"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] in ['PASTURE','COOP'] and 'animal' in curr_tile.keys() and curr_tile['animal'] in ['GOOSE','COW','SHEEP'] and not getattr(curr_tile,'fed_today',False) and 'WHEAT' in inventories[worker].keys() and inventories[worker]['WHEAT'] > 0:
                    return "FEED"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] in ['PASTURE','COOP'] and 'animal' in curr_tile.keys() and curr_tile['animal'] in ['GOOSE','COW','SHEEP'] and getattr(curr_tile,'fed_today',False) and  not getattr(curr_tile,'cared_today',False):
                    return "CARE"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] in ['PASTURE','COOP'] and 'animal' in curr_tile.keys() and curr_tile['animal'] in ['GOOSE','COW','SHEEP'] and getattr(curr_tile,'fertilizer_available',False):
                    return "COLLECT_FERTILIZER"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] == "WEED":
                    return "DIG"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] == 'PLANT' and curr_tile['watered_today'] == False:
                    return "WATER"
                elif hasattr(curr_tile,"kind") and curr_tile['kind'] == 'PLANT' and getattr(curr_tile,"yield_units",0) > 0 and 'FERTILIZER' in inventories[worker] and  inventories[worker]['FERTILIZER'] > 0:
                    return "FERTILIZE"

                # print(f"AGENT {worker} IS MOVING TOWARDS {goal} WITH CURR LOCATION {curr}")
                return move_toward(curr,goal,tiles)



# In[15]:


def masking_fields(tiles):
    tile_array = np.asarray(tiles)
    valid_indx = tile_array != 'LOCKED'

    tile_array = tile_array[valid_indx]

    filtered = np.where(tile_array != None,1,0)

    return filtered    


# In[16]:





# In[17]:


def harvestable(tile, current_day,price):
        age = current_day - tile['planted_day']
        crop_info = OBJECT_TYPES[tile['crop']]
        if crop_info['max_yield_unfertilized'] is None :
             crop_info['max_yield_unfertilized'] = crop_info['max_yield']
        if (( tile['fertilized_until_day'] != -1 and tile['yield_units'] == crop_info['max_yield']) 
        or (tile['fertilized_until_day'] == -1 and tile['yield_units'] == crop_info['max_yield_unfertilized'] 
            if crop_info['max_yield_unfertilized'] is not None else crop_info['max_yield'])
        or (current_day == 29 and tile['yield_units'] >= 2) 
        or (price > crop_info['base_market_price']*1.15 and tile['yield_units'] >= 2)):

            return "IMMEDIATE"

        return (tile['fertilized_until_day'] != -1 and tile['yield_units'] == crop_info['max_yield']//2 + 1) or (tile['fertilized_until_day'] == -1 and tile['yield_units'] == crop_info['max_yield_unfertilized']//2 + 1)

def harvestable_animal(tile,current_day,price):

    age = current_day - tile['placed_day']
    animal_info = OBJECT_TYPES[tile['animal']]

    if (tile['yield_units'] == animal_info['max_held']) or (current_day == 29 and tile['yield_units'] >= 1) or (int(price) > animal_info['base_market_price']*1.15 and tile['yield_units'] >= 2):

        return "IMMEDIATE"

    return tile['yield_units'] > 2

def last_day_harvestable(tile,current_day):

    if hasattr(tile,'animal'):
        info = OBJECT_TYPES[tile['animal']]
        if tile['yield_units'] >= 1 :
            return True
        else:
            return False
    elif hasattr(tile,'crop'):
        age = current_day - tile['planted_day']
        info = OBJECT_TYPES[tile['crop']]
        if age >= info['time_to_first_yield_days']:
             return True
        else:
             return False


# In[18]:


def build_task_queue(obs,tiles):
    tasks = []
    price_list = obs['market']['prices']  

    for x, row in enumerate(tiles):
        for y, tile in enumerate(row):
            if tile == 'LOCKED' or tile is None:
                continue

            if isinstance(tile, dict):
                kind = tile.get('kind')
                if kind == 'PLANT':
                      species = tile['crop']
                else :
                      species = getattr(tile,'animal',None) 

                if kind == 'PLANT' and obs['day'] == 29 and last_day_harvestable(tile,obs['day']):
                                    tasks.append({"priority": -1, "pos": (x, y), "action": ["HARVEST"]})
                elif kind == 'PLANT' and harvestable(tile, obs['day'],price_list[species]) == 'IMMEDIATE':
                    tasks.append({"priority": 1, "pos": (x, y), "action": ["HARVEST"]})
                elif kind == 'PLANT' and not tile.get('watered_today', False) and tile.get('consecutive_unwatered') >= 1:
                    tasks.append({"priority": 2, "pos": (x, y), "action": ["WATER"]})
                elif kind == 'PLANT' and harvestable(tile, obs['day'],price_list[species]):
                    tasks.append({"priority": 3, "pos": (x, y), "action": ["HARVEST"]})
                # elif kind == 'PLANT' and not tile.get('watered_today', False) and tile.get('consecutive_unwatered') == 0:
                    # tasks.append({"priority": 5, "pos": (x, y), "action": ["WATER"]})


                elif kind in ('COOP', 'PASTURE') and tile.get('animal') is not None:
                    if obs['day'] == 29 and last_day_harvestable(tile,obs['day']): 
                                                tasks.append({"priority": -1, "pos": (x, y), "action": ["HARVEST"]})
                    elif harvestable_animal(tile, obs['day'],price_list[OBJECT_TYPES[species]['product']]) == 'IMMEDIATE':
                                    tasks.append({"priority": 1, "pos": (x, y), "action": ["HARVEST"]})
                    elif not tile.get('fed_today', False) and tile.get('consecutive_unfed') >= 1:
                        tasks.append({"priority": 0, "pos": (x, y), "action": ["FEED"]})
                    elif not tile.get('fed_today', False) and tile.get('consecutive_unfed') == 0:
                        tasks.append({"priority": 3, "pos": (x, y), "action": ["FEED"]})

                    elif  harvestable_animal(tile, obs['day'],price_list[OBJECT_TYPES[species]['product']]): 
                            tasks.append({"priority": 3.5, "pos": (x, y), "action": ["HARVEST"]})

                    elif not tile.get('cared_today', False) and tile.get('fed_today',False):
                        tasks.append({"priority": 4, "pos": (x, y), "action": ["CARE"]})
                    elif tile.get('fertilizer_available', False):
                        tasks.append({"priority": 6, "pos": (x, y), "action": ["COLLECT_FERTILIZER"]})


    return sorted(tasks, key=lambda t: t["priority"])


# In[19]:


def coord_flip(arr,quadrant):

    if quadrant == 'NW':
        pass
    elif quadrant == 'NE':
        return np.stack((arr[:,0],9-arr[:,1]),axis = 1)
    elif quadrant == 'SW':
        return np.stack((9-arr[:,0],arr[:,1]),axis = 1)
    else:
        return np.stack((9 - arr[:,1],9 - arr[:,0]),axis = 1)


# In[20]:





# In[21]:


def buy_resource(money,price_list,curr_day):
    best_seed = ''
    max_ROI_val = 0
    for items in OBJECT_TYPES.keys():    
        yield_cost = OBJECT_TYPES[items]["yield_per_tile_per_day"] 
        action_cost = OBJECT_TYPES[items]['action_cost'] + 1
        try:
            price = price_list[items]
            if items in ['COW','GOOSE','FERTILIZER','SHEEP']:
                continue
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
            price = price_list[OBJECT_TYPES[items]['product']]
            if 29 - curr_day >= OBJECT_TYPES[items]['time_to_first_yield_days']:
                ROI = price * (29 - curr_day - OBJECT_TYPES[items]['time_to_first_yield_days'])/(price_list['WHEAT']*OBJECT_TYPES[items]['subsequent_yields']['interval_days'] * action_cost * seed_cost)

            else :
                continue
    return best_seed




# In[22]:


def dist(start,end):

    return int(np.abs(start[0] - end[0]) + np.abs(start[1] - end[1]))



# In[23]:


QUAD_LIST = ['NW','NE','SE','SW']


# In[24]:


LAND_PRICE = [0,1000,2000,4000]


# In[25]:


from itertools import islice


# In[26]:


def shuffle_keypoints(next_quad):
    global parse_list,ptr_list
    proxy = KEYPOINTS_ORG
    if next_quad == 'NE':
        order = [1,0,3,2]
        ptr_list = [ptr_list_org[i] for i in order]
        proxy = [KEYPOINTS_ORG[i] for i in order]
        parse_list = [len(proxy[i]) for i in range(4)]
    elif next_quad == 'SE':
        order = [3,1,2,0]
        ptr_list = [ptr_list_org[i] for i in order]
        proxy = [KEYPOINTS_ORG[i] for i in order]
        parse_list = [len(proxy[i]) for i in range(4)]
    elif next_quad == 'SW':
        order = [2,0,3,1]
        ptr_list = [ptr_list_org[i] for i in order]
        proxy = [KEYPOINTS_ORG[i] for i in order]
        parse_list = [len(proxy[i]) for i in range(4)]
    return proxy


# In[27]:


def buy_land(tiles,quandrants,money):

    filtered = masking_fields(tiles)
    # check_weed = np.vectorize(
    # lambda x :  hasattr(x,'kind') and x.kind == 'WEED'
    # )
    if np.average(filtered) <=0.1 and len(quandrants) < 3 and money > LAND_PRICE[len(quandrants)] + 500:
        global KEYPOINTS,ptr_list
        ptr_list = ptr_list_org.copy()
        # KEYPOINTS = shuffle_keypoints(QUAD_LIST[len(quandrants)])
        KEYPOINTS = KEYPOINTS_ORG.copy()
        # pprint(f" THIS IS THE ORIGINAL{KEYPOINTS_ORG}")
        # pprint(f" THIS IS THE RESHUFFLED{KEYPOINTS}")

        key_coords_arr = np.asarray(KEYPOINTS[0] + KEYPOINTS[1] + KEYPOINTS[2] + KEYPOINTS[3])
        res = coord_flip(key_coords_arr,QUAD_LIST[len(quandrants)])
        true_res = [tuple((int(x),int(y))) for [x,y] in res[:,]]#type:ignore
        iterator = iter(true_res)
        KEYPOINTS = [list(islice(iterator, size)) for size in parse_list]
        # print(KEYPOINTS)
        return True
    else:
        return False  




def find_indices(arr,elem):
    return np.argwhere(arr == elem)


# In[34]:


hasattr_vec = np.vectorize(hasattr)
getattr_vec = np.vectorize(getattr)


# In[35]:


def nearest_block(tiles,curr_pos,prev_coord):

    tile_array = np.asarray(tiles)
    curr_pos = np.asarray(curr_pos)
    x , y = tile_array.shape[0] , tile_array.shape[1]
    valid_indx = np.arange(0,tile_array.shape[0]*tile_array.shape[1])
    tile_array_cpy = np.asarray(tiles).reshape((x*y, 1))
    valid_indx = np.resize(valid_indx,(x,y))
    valid_indx = find_indices(valid_indx,valid_indx)
    # return valid_indx.shape,tile_array_cpy.shape
    # lock_condn = (tile_array_cpy == 'LOCKED')
    lock_condn = (tile_array_cpy == 'LOCKED').reshape(-1)
    # kind_condn = hasattr_vec(tile_array_cpy,'kind') & np.isin(getattr_vec(tile_array_cpy,'kind',None),['PLANT','PASTURE','COOP'])
    kind_condn = (hasattr_vec(tile_array_cpy,'kind') & 
              np.isin(getattr_vec(tile_array_cpy,'kind',None), ['PLANT','PASTURE','COOP'])).reshape(-1)
    # prev_condn = np.isin(valid_indx,prev_coord)
    prev_coord_arr = np.asarray(prev_coord).reshape(-1, 2)
    prev_condn = (valid_indx[:, None, :] == prev_coord_arr[None, :, :]).all(-1).any(-1)
    # valid_indx = np.where(lock_condn | kind_condn | prev_condn, np.asarray([np.inf,np.inf]),valid_indx)
    mask = lock_condn | kind_condn | prev_condn  

    valid_indx = np.where(mask[:, None], np.array([np.inf, np.inf]), valid_indx)
    # return valid_indx.shape,valid_indx
    valid_indx = valid_indx - curr_pos
    # return valid_indx
    res = np.abs(valid_indx[:,0]) + np.abs(valid_indx[:,1])
    # return valid_indx
    true_min = int(np.argmin(res))
    # return true_min
    return (true_min // x, true_min % x)




# In[36]:


import kaggle_environments


# In[37]:


def no_of_animals(tiles):

    count = 0
    for x, row in enumerate(tiles):
        for y, tile in enumerate(row):
            if isinstance(tile,kaggle_environments.utils.Struct) and hasattr(tile,'animal') and getattr(tile,'kind',None) is not None:
                count += 1

    return count 


# In[38]:


def get_alt(seed_stock,active_seed,second_seed = None) :
    for seed , quantity in seed_stock.items():
        if second_seed is None :
            if quantity > 0 and seed != active_seed:
                second_seed = seed
                return second_seed
                break
        else :
            if quantity > 0 and seed not in  [active_seed,second_seed]:
                alt_seed = seed
                return alt_seed
                break


# In[39]:


# curr_locations is (x,y)
#tiles are (x,y)
# move_toward is (x,y)
# build_task_quene is (x,y)
# no_of_animals is (x,y)
# explore is (x,y)


# In[40]:


def test(obs):
        global buy,explore_mode,KEYPOINTS,ptr_list

        player = obs['player']
        farm = obs['farms'][player]
        farmer_pos = tuple(farm['farmer'][::-1])
        farmer_pos_list = [farmer_pos]
        hand_positions = [tuple(h[::-1]) for h in farm['hands']]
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
        inventory = private['inventories']
        day = obs['day']
        crop = buy_resource(my_money,market_price,day) or 'WHEAT'
        curr_workers = 1 + len(curr_hands)

        if day == 0 and hour == 0:
                buy = None
                explore_mode = None
        if day == 0 and hour == 0:
                KEYPOINTS = KEYPOINTS_ORG.copy()
                ptr_list = ptr_list_org.copy()
        if hand_positions :
                        curr_locations = farmer_pos_list + hand_positions

        else :
                        curr_locations = farmer_pos_list


        assigned_actions = [[]]*curr_workers  #assigned actions for helpers and farmer
        THRESHOLD = 1.15



        for item , count in shed.items():

                try:
                        if item in ['GOOSE','COW','SHEEP']:
                                continue
                        if count > 0 and (market_price[item] >= THRESHOLD * OBJECT_TYPES[item]["base_market_price"] or  day == 29 or  count > 15) and item != 'WHEAT':
                                market_orders.append(["SELL",item,min(count,10)])
                        elif count > 0 and ((market_price[item] >= THRESHOLD * OBJECT_TYPES[item]["base_market_price"] and count > 25) or  day == 29) and item == 'WHEAT':
                                market_orders.append(["SELL",item,min(count,10)])
                except KeyError :
                        if item in ['GOOSE','COW','SHEEP']:
                                continue
                        if count > 0 and (market_price[item] > THRESHOLD * OBJECT_TYPES[prod_dict[item]]["base_market_price"] or day == 29 or count > 15):
                                market_orders.append(["SELL",item,min(count,10)])
                except TypeError:
                        if count > 0 and (market_price[item] >= THRESHOLD * OBJECT_TYPES[item]["buy_price"] or  day == 29):
                                market_orders.append(["SELL",item,min(count,10)])

        if hour == 23:

                buy = buy_land(tiles,quadrants,my_money)
                explore_mode = buy

                if buy and crop != None and my_money > 200 and seed_stock[crop] < 4:
                                market_orders.append(["BUY_LAND"]) 
                                market_orders.append(["BUY",crop,min((my_money - 160)//OBJECT_TYPES[crop]['seed_price'],5)])

        if day <= 28 and hour == 0 and shed['WHEAT'] < 2 * no_of_animals(tiles):

                market_orders.append(["BUY_PRODUCT","WHEAT",min(no_of_animals(tiles) * (28 - day)*shed['WHEAT'] - shed['WHEAT'],my_money//market_price['WHEAT'])])

        if crop not in ['',None] and seed_stock[crop] < 7 and day > 0 :

                market_orders.append(["BUY_SEED",crop,min((my_money - 300)/OBJECT_TYPES[crop]["seed_cost"],6)])

        prev_coord = [(None,None)]*curr_workers

        if day == 0 or  explore_mode:



                if day == 0:
                        req_works = min(3 - curr_workers,8)
                else :
                        req_works = min(3*len(quadrants) , 8)

                for _ in range(req_works):

                        market_orders.append(["HIRE"])


                if hour == 0 and day == 0 :
                        market_orders.append(["BUY_SEED",'WHEAT',15])
                        market_orders.append(["BUY_ANIMAL","COW",2])
                        market_orders.append(["BUY_ANIMAL","SHEEP",1])
                        market_orders.append(["BUY_ANIMAL","GOOSE",1])
                        market_orders.append(["BUY_PRODUCT","WHEAT",20])
                elif explore_mode and hour == 0:
                        market_orders.append(["BUY_SEED",crop,min(15,(money-200)/OBJECT_TYPES['WHEAT']['seed_cost'])])


                # the assigned actions are executed in sequence like farmers will be performed first and then the workers(which are also internally sequenced based on hiring order)
                for i in range(curr_workers):


                        for seed , quantity in seed_stock.items():
                                if quantity > 0:
                                        active_seed = seed
                                        seed_stock[seed] -= 1
                                        break
                                else :
                                        active_seed = None

                        if curr_locations[i] == KEYPOINTS[i][ptr_list[i]] :
                                ptr_list[i] -= 1

                        goal = KEYPOINTS[i][ptr_list[i]]

                        assigned_actions[i] = [explore(hour,curr_locations[i],farm,goal,inventory,i,shed,day)]

                        if isinstance(assigned_actions[i][0],list) :
                                assigned_actions[i] = assigned_actions[i][0]    
                        elif isinstance(assigned_actions[i][0],tuple):
                                assigned_actions[i] = list(assigned_actions[i][0]) 

                        elif assigned_actions[i] == ['PLANT']:

                                if i == 0:
                                        assigned_actions[i] = ['PLANT',active_seed]

                                elif any(assigned_actions[j] != ['PLANT',active_seed] or curr_locations[j] != curr_locations[i] for j in range(i)):

                                        assigned_actions[i] = ['PLANT',active_seed]
                                else:
                                        
                                        assigned_actions[i] = ['WATER']

                if day == 0 and hour == 0 and assigned_actions == []:
                        assigned_actions = [['BUILD_PASTURE']]

                

                


        else:               
               

                req_works = min(5 * len(quadrants) -curr_workers,8)

                for _ in range(req_works):
                                market_orders.append(["HIRE"])

                tasks = build_task_queue(obs,tiles)

                if day == 29:
                        curr_indx = 0
                        while curr_indx < len(tasks):
                                if tasks[curr_indx]['action'] not in [["HARVEST"],["COLLECT_FERTILIZER"]]:
                                        tasks.pop(curr_indx)
                                else:
                                        curr_indx += 1


                count_feed_0 = 0
                for task in tasks :
                        if task['priority'] == 0:
                                count_feed_0 += 1


                        

                

                for i in range(curr_workers):

                        if day == 0:
                                assigned_actions = [['PICKUP','WHEAT',shed['WHEAT']//(curr_workers + req_works )]]

                        curr_bloc = tiles[curr_locations[i][0]][curr_locations[i][1]]

                        for seed , quantity in seed_stock.items():
                                                        if quantity > 0:
                                                                active_seed = seed
                                                                seed_stock[seed] -=1
                                                                break
                                                        else :
                                                                active_seed = None

                        min_dist = min(SHED_TILE_LIST,key= lambda t: dist(curr_locations[i],t))



                        if day == 29 and dist(curr_locations[i],min_dist) == 22 - hour:

                                assigned_actions[i] = [move_toward(curr_locations[i],min_dist,tiles)]
                                continue

                        if day == 29 and hour >= 3 and sum(inventory[i].values()) > 0 and curr_locations[i] in SHED_TILE_LIST:
                                assigned_actions[i] = ['DROP']
                                for values,quantity in inventory[i].items():
                                        if quantity > 0:
                                                market_orders.append(['SELL',values,quantity])
                                continue


                        if hour == 0:
                                assigned_actions = [['PICKUP','WHEAT',min(no_of_animals(tiles) + 4 , shed['WHEAT'])]]
                                break

                        if tasks:

                                # if day == 1:

                                        # print(f"The if block is excuting for day {day} and the len(tasks) is {len(tasks)} for hour {hour}")


                                nearest = min(tasks,key = lambda t : 0.7*dist(curr_locations[i],t['pos']) + 1.0*t['priority']) #values to be adjusted

                                if nearest['priority'] == 0 and nearest['action'] == 'FEED' and curr_locations[i] in SHED_TILE_LIST and not 'WHEAT' in inventory[i].keys() and day < 29 :
                                        if i != 0:
                                                assigned_actions[i] = ['PICKUP','WHEAT',shed['WHEAT']//(curr_workers)]
                                                continue

                                if nearest['priority'] == 0 and not 'WHEAT' in inventory[i].keys():

                                        task_compro = [i for i in tasks if i['priority'] > 0]
                                        if curr_locations[i] in SHED_TILE_LIST and shed['WHEAT'] > 0:
                                                assigned_actions[i] = ['PICKUP','WHEAT',max(shed['WHEAT']//3,1)]
                                                continue

                                        elif task_compro != []:
                                                nearest = min(task_compro,key = lambda t : dist(curr_locations[i],t['pos']) + 100*t['priority'])
                                                continue
                                        else :
                                                pass


                                else:
                                        tasks.remove(nearest)        


                                if hasattr(curr_bloc,'kind') and getattr(curr_bloc,'kind',None) == 'PLANT' and not getattr(curr_bloc,'watered_today',False) and 23 - hour > dist(curr_locations[i],nearest['pos']):
                                        if any(assigned_actions[j] != 'WATER' or curr_locations[j] != curr_locations[i] for j in range(i)):
                                                assigned_actions[i] = ['WATER']
                                                prev_coord[i] = curr_locations[i] 

                                elif hasattr(curr_bloc,'kind') and getattr(curr_bloc,'kind',None) in ['PASTURE','COOP'] and 'animal' in curr_bloc.keys() and curr_bloc['animal'] is not None and getattr(curr_bloc,'fed_today',False)  and 23 - hour > dist(curr_locations[i],nearest['pos']) and 'WHEAT' in inventory[i].keys():
                                                                        
                                                                        if any(assigned_actions[j] != 'FEED' or curr_locations[j] != curr_locations[i] for j in range(i)):
                                                                                assigned_actions[i] = ['FEED']
                                                                                prev_coord[i] = curr_locations[i]
                                elif not hasattr(curr_bloc,'kind') and curr_bloc != 'LOCKED' and active_seed is not None and seed_stock[active_seed] > 0 and ((nearest['priority'] > 3) or (nearest['priority'] <= 3 and 23 - hour > dist(curr_locations[i],nearest['pos']))):

                                                                        if any(assigned_actions[j] != ['PLANT',active_seed] or curr_locations[j] != curr_locations[i] for j in range(i)):
                                                                                assigned_actions[i] = ['PLANT',active_seed]
                                                                                prev_coord[i] = curr_locations[i]

                                elif hasattr(curr_bloc,'kind') and getattr(curr_bloc,'kind',None) in ['PASTURE','COOP'] and 'animal' in curr_bloc.keys() and curr_bloc['animal'] is not None and getattr(curr_bloc,'fed_today',False) and not getattr(curr_bloc,'cared_today',False) and 23 - hour > dist(curr_locations[i],nearest['pos']) :
                                        
                                        if any(assigned_actions[j] != 'CARE' or curr_locations[j] != curr_locations[i] for j in range(i)):
                                                assigned_actions[i] = ['CARE']
                                                prev_coord[i] = curr_locations[i]
                                elif hasattr(curr_bloc,'kind') and getattr(curr_bloc,'kind',None) == 'WEED'  and 24 - hour >= dist(curr_locations[i],nearest['pos']):
                                                assigned_actions[i] = ['DIG']


                                else:

                                        if curr_locations[i] == nearest['pos'] :
                                                
                                                assigned_actions[i] = nearest['action']
                                                prev_coord[i] = nearest['pos'][::-1]
                                                if nearest in tasks:
                                                        tasks.remove(nearest)

                                        else :
                                                
                                                assigned_actions[i] = [move_toward(curr_locations[i],nearest['pos'],tiles)]
                                                prev_coord[i] =  (curr_locations[i][0] + VALID_MOVES_DICT[assigned_actions[i][0]][0],curr_locations[i][1] + VALID_MOVES_DICT[assigned_actions[i][0]][1]) 
                                                if nearest in tasks:
                                                        tasks.remove(nearest)
                                # if day == 2:
                                        # print(f"assigned actions for hour {hour} and {assigned_actions,nearest,i}")        


                        else :

                                        
                                        # This is not executing for 
                                        nearest = nearest_block(tiles,curr_locations[i],prev_coord)


                                        
                                        if curr_locations[i] == nearest :
                                                
                                                
                                                if active_seed is not None :
                                                        assigned_actions[i] = ['PLANT',active_seed]
                                                else:
                                                        assigned_actions[i] = ["PASS"]
                                        else :

                                                assigned_actions[i] = [move_toward(curr_locations[i],nearest,tiles)]
                                        prev_coord[i] = nearest
                        # if day == 1:
                                # print(assigned_actions , [index for index in range(len(assigned_actions)) if assigned_actions[index] == []] )

                

        farmer_action = assigned_actions[0] or ["PASS"]

        hand_actions = [a or ["PASS"] for a in assigned_actions[1:]]


        return {"farmer":farmer_action,"hands":hand_actions,"market":market_orders}











