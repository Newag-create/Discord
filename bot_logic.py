import random
import requests
def gen_pas(pass_length):
    elements = "+-/*!&$#?=@<>qwertyuiopasdfghjklzxcvbnm[]}{|1234567890"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)

    return password
def coin_toss():
    coin = ["orzeł", "reszka"]
    toss = random.choice(coin)
    if toss == "orzeł":
        print(" orzeł.")
    else:
        print(" reszka")
    return toss 
def emoi():
    e = "😀🍹🌜🙍🏻🎾☢️🙍🏽‍♀️🙍🏻‍♀️👧🏼⚗️🤵🏾‍♀️👦🏼🆗🏳️🧬🤵🏾‍♂️👦🏽®️🧑🏿🆕©️🧒🏿🏁🔭🆒⁉️🔣🔡🔢🔠✔️♻️💱™️🌡️❌🧻❗‼️🟰✖️❓⏸️➖⏮️▶️➗⚛️➕⬅️⏪⏩🔃☯️☦️✝️⬇️⬆️➡️🗝️🛒⚔️🧲🔒🏹🛁🛠️🌊☁️🎺🌎📏📋✂️💎☣️🔔⛈️🕶️🌠🌧️⛄🏔️🌩️🌠🚙🌕☔☄️🕒🛸🌘⏳🚉🎈🚦🏦🚊🌍🚂🚃🏡⛰️🚄🛝⛲🕌🏖️🌃🗻🪨⛩️🧭🏗️🎆♟️🥫🏝️🏕️⚽🏛️🎊🌋🏒🎯🧱🌏🪡⛳🥊🧶⛸️🎮🎁🥋🎳🎖️🏐🎯🎉🎃🥏🎄🏅🏆🏀☕🥎🍧😃🧊😄🍆🪀🍪🍮🍜🎲🎱🧩♠️🎫🀄🍡🍪🥞🍳🍾🫜🥫🍘🍨🌽🍚😁🫕🍣🥫🥪🪺🥑🍃🍌🥚😆🫠😇🥰😜😍🙃😋🌲🫥👨‍💻😶‍🌫️🤑🙂‍↔️👨‍🍳🥵🥶🤠😎🥳🧐😲🥱💀👻😻💗💌🌶️❤️💯👋🐣🌵🦐🐬🪼🦘🐍🤴🌹🍄🧖🦍🦙🐑🫂🧑‍🔬🍇🦹‍♂️👍🍋‍🟩🧑‍🚒👸🫛🍞🥐👊👮‍♂️🕷️🍒👏🌭🥞🐟🍣🧊🍲🌳🦞🐒🫶🧔🌯🙎‍♀️👧🦍👩‍🌾👴🧊🍠🦧🤺🌶️🦝🍚🦓🍕🚴🍿🦃🍂🙎🐺🧓🦏🦚👊✌️🐟👩‍🦱🦖"
    emoij = random.choice(e)
    print(emoij)
    return emoij
def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']