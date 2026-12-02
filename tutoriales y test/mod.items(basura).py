items = {
        "weapon_stats": {"long_range": {
                         "Baby staff": {"damage":
                                       {"pasive_damage":19,
                                        "skill1":"fireboll",
                                        "skill2":"psychological poison",
                                        "skill3":"mana recharge",
                                        "price":99}
                                       },
                        },
                         "low_range": {
                         "Spoon": {"damage":
                                   {"pasive_damage":30,
                                    "skill1":"impotent stab",
                                    "skill2":"none",
                                    "skill3":"none",
                                    "price":33}
                                   },
                         "Killdragons sword": {"damage":
                                               {"pasive_damage":499,
                                                "skill1":"bisectional disjunction",
                                                "skill2":"isomeric compression",
                                                "skill3":"non-euclidean severance",
                                                "price":4999}
                                              },
                         "Leaf": {"damage":
                                  {"pasive_damage":5,
                                   "skill1":"none",
                                   "skill2":"none",
                                   "skill3":"none",
                                   "price":1}
                                   },
                         "Little pencil": {"damage":
                                           {"pasive_damage":2,
                                            "skill1":"none",
                                            "skill2":"none",
                                            "skill3":"none",
                                            "price":0}
                                         }}},
        
        "potion_effects": {"health potions": {
                         "Small healing potion": {"effects": 
                                                  {"health_boost":300,
                                                  "skill1":"potion sickness 1",
                                                  "skill2":"none",
                                                  "skill3":"none",
                                                  "price":10}
                                                  },
                                                  
                         "Medium healing potion": {"effects":
                                                  {"health_boost":600,
                                                   "skill1":"potion sickness 2",
                                                   "skill2":"none",
                                                   "skill3":"none",
                                                   "price":25}
                                                  },
                         "Big healing potion": {"effects":
                                               {"health_boost":1000,
                                                "skill1":"potion sickness 3",
                                                "skill2":"none",
                                                "skill3":"none",
                                                "price":40}
                                                }}}
                                                }

for armal in items["weapon_stats"]["long_range"]:
    items["weapon_stats"]["long_range"][armal]["attributes"] = {"price":items['weapon_stats']["long_range"][armal]["damage"]["price"] }
    del items['weapon_stats']["long_range"][armal]["damage"]["price"]

for armac in items["weapon_stats"]["low_range"]:
    items["weapon_stats"]["low_range"][armac]["attributes"] = {"price":items['weapon_stats']["low_range"][armac]["damage"]["price"] }
    del items['weapon_stats']["low_range"][armac]["damage"]["price"]

for pocion in items["potion_effects"]["health potions"]:
    items["potion_effects"]["health potions"][pocion]["attributes"] = {"price":items['potion_effects']["health potions"][pocion]["effects"]["price"]}
    del items['potion_effects']["health potions"][pocion]["effects"]["price"]
    
print(items)


