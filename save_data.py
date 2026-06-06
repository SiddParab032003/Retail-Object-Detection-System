import json
import shopping_data


def save_data():

    data = {

        "pending": shopping_data.pending_items,

        "picked": shopping_data.picked_items,

        "active": shopping_data.active_item

    }

    with open("shopping_state.json","w") as f:

        json.dump(data,f)


def load_data():

    try:

        with open("shopping_state.json","r") as f:

            return json.load(f)

    except:

        return {

            "pending":[],

            "picked":[],

            "active":None

        }