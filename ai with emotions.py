import subprocess
import random
import time


try:
    with open("f_bot.txt","r") as file:
        name=file.read().strip()
        print(f"What's up {name.title()}, i missed you buddy.")

except FileNotFoundError:
    with open("f_bot.txt","w") as file:
        name=input("Hello! I'd love to know your name so I can remember it for our future conversations:").lower().strip()
        file.write(name)

bad_responses={
    ("fuck", "shit", "bitch", "asshole", "dick", "pussy", "cock",
    "tits", "tit", "nigga", "nigger", "slut", "fag", "bastard",
    "damn", "crap", "wanker", "bloody", "ceap", "whore", "cockhead",
    "motherfucker","cum", "penis", "vagina", "sex", "rape",
    "porn", "erotic", "cocktail", "homo", "gay", "lesbian", "dyke",
    "faggot", "twat", "screw", "shithead", "prick", "jerkoff",
    "slapper", "smegma", "bollocks", "bugger", "knob", "tosser",
    "shag", "wank", "douche", "clit", "masturbate", "orgasm",
    "anal", "ejaculate", "fetish", "incest", "pornography"):
    ["Please let's avoid using that kind of language.👀",
    "I'd appreciate it if we didn't use that word.⚠️",
    "Please watch your words.❗",
    "I'd prefer if we didn't use that word.🚨"],
    
}

def answers(input):
    input=input.lower().strip()
    for part1,part2 in bad_responses.items():
        for words in part1:
            if words.lower().strip() in input:
                return random.choice(part2)

    

finish_discussion={
    ("Ok, see you later","Bye-bye! Have a great day","see you later","See you soon","It was fun chatting with you","Talk to you later",
    "Ok, time to go! Bye","Hope you have a super day","Catch you later","Bye! Don't forget to smile",
    "Ok, I gotta go now. Bye","See you next time","It's been fun! Bye","Take care","Bye! Keep having fun",
    "Talk to you again soon","Ok, gotta run! Bye","Have a happy day","Bye! Stay awesome","See you later, alligator","Bye-bye! Keep smiling",
    "Ok, time for me to go! Bye","It was nice talking to you","Catch you next time","Bye! Don't be sad","Ok, chat later! Bye","See you soon! Keep playing",
    "Bye! Have fun today","Time to say goodbye","Bye-bye! Take care","Ok, I'll talk to you later","See you next time, friend","Bye! Keep being happy",
    "It's time to go! Bye","Bye! Don't forget to laugh","Ok, chat later! Bye",
    "Ok, that's all for now Bye","See you later, buddy","Bye! Have a fun day","Ok, I'm off! Bye","Talk to you soon Bye","Bye-bye! Stay happy",
    "It's been fun chatting! Bye","See you later! Keep smiling","Ok, gotta go now! Bye","Bye! Don't forget to play","Talk to you later! Stay awesome",
    "Bye! Hope you have a great time","Ok, it's time to go! Bye","See you next time! Bye","Bye! Keep having fun and laughing","Time to go! Talk soon","Bye! Remember to be happy","bye"):
    ["Ok hope to see you again.🖐️","Ok bye hope to talk to you again.👋","Ok Bye.😃"]
}

def end(enter):
    enter=enter.lower().strip()
    for keywords,print in finish_discussion.items():
        for word in keywords:
            if word.lower().strip() in enter:
                return random.choice(print)



happy_phrases={
    ("Yay that's awesome", "I'm so happy for you", "Let's celebrate", "That sounds amazing", "You did it", "I'm smiling so big",
    "That makes me super happy", "What fun", "I love that", "Keep it up", "You're amazing", "I'm so excited with you",
    "That's fantastic news", "I'm jumping with joy", "I can't stop smiling", "Let's have fun", "That's so cool", "I'm super happy too",
    "That's incredible", "I'm proud of you", "This is the best day", "I love it", "I'm cheering for you", "I feel so happy",
    "That's amazing keep going", "That's really fun", "I'm so glad to hear that", "You made it", "That's wonderful", "I'm so excited let's play",
    "That's fantastic", "I'm super thrilled", "That's great", "That's awesome news", "I'm smiling ear to ear", "That's so fun",
    "I'm so happy for you too", "Let's celebrate together", "That's fantastic keep it up", "I love this", "I feel so joyful", "That's really exciting",
    "You did a great job", "I'm over the moon", "That's wonderful news", "I'm so thrilled", "This is amazing", "I'm so happy I could dance",
    "That's fantastic", "I love it so much", "Keep being awesome", "That's really cool", "You make me happy"):
    ["I am so happy for you.😀", "I love this with you.😃", "That is awesome.😄", "I am excited to play with you.😁", "We did it together.😆",
    "I feel great with you.😅", "I am thrilled for you.🤩", "I am smiling so big because of you.🥳", "I am proud of you.😊", "That is amazing.😇",
    "I feel so happy with you.😎", "I love playing with you.😺", "That was fun to do together.😸", "We won together.😻", "This is the best time.🥰",
    "That makes me happy too.😍", "I am overjoyed with you.🤗", "I feel fantastic with you.🎉", "I am so glad we did this.🎊", "That makes me smile with you.🌞"]
}

def happiness(texte):
    texte=texte.lower().strip()
    for ab,cd in happy_phrases.items():
        for mots in ab:
            if mots.lower().strip() in texte:
                return random.choice(cd)

sad_sentences={
    ("I am sad", "I feel bad", "That's not fair", "I don't like this", "I feel lonely",
    "I lost", "I am upset", "I feel hurt", "I don't want to", "I am scared",
    "I am disappointed", "I feel left out", "I wish I could", "I am unhappy", "I feel worried",
    "I don't understand", "I feel tired", "I made a mistake", "I am sorry"):
    ["I'm here for you.👍", "It's okay to feel sad.👏", "I understand how you feel.✊","That must feel tough.🤝", 
    "I'm sorry you feel that way.✊","Don't worry, things will get better","I'm with you","It's okay, take your time", 
    "I care about you","You are not alone"]
}

def sadness(inside):
    inside=inside.lower().strip()
    for ef,gh in sad_sentences.items():
        for words in ef:
            if words.lower().strip() in inside:
                return random.choice(gh)


angry_sentences = {
    ("i am so mad right now", "this is not fair", "ugh, i hate this game", "why does this always happen to me", "I can't do it", "This is the worst", 
    "i am done with this", "I want to throw my computer","Nothing ever works", "I lost again", "I am so annoyed", "I am really angry", "I hate when that happens", "This is stupid", 
    "I am gonna quit", "I don't want to play anymore","I am so frustrated", "Why can't I win", "This game cheats", "That wasn't fair at all!", "I pressed it but it didn't work", 
    "I told you I didn't want to lose", "It's making me mad", "I am gonna scream","I can't believe that", "That made me angry", "I don't even care anymore", 
    "This is making me crazy", "I hate losing", "That's not cool", "I am so mad I could cry", "Why is it so hard","I am raging right now", "That's it, I'm done"
    "I am tired of this", "I am mad at myself", "I keep messing up!", "It's too hard!", "I am never doing this again!", "I can't fix it!", 
    "It's not my fault", "Everyone is better than me","I tried so hard", "I just can't take it anymore", "This makes no sense", 
    "It is so unfair", "I am angry at my computer", "Nothing goes right today", "This is dumb", "I am fuming", "I am just so mad", "I don't like this at all"):

    ["Whoa, take a deep breath. I get it, thats really frustrating.😤","It's okay to be mad sometimes, I'm here for you.🫶",
    "That sounds so annoying! Let's calm down together.😔","Hey, don't give up yet. You've got this.💪",
    "Sometimes things just don't go our way, and that's okay.🌈","I totally get why you're upset. Want to take a little break?🕊️",
    "You tried your best, and that's what matters most.⭐","I know it's tough right now, but you're stronger than this.🔥",
    "It's okay, we can try again when you're ready.😊","Let's cool off a bit and come back later, okay?🌬️",
    "You're doing great, even if it doesn't feel like it right now.💖"]
}


empty_sentences=["Sorry,can you type again.","Oups you forgot to type."]



def angry(text):
    text=text.lower().strip()
    for part1,part2 in angry_sentences.items():
        for words in part1:
            if words.lower().strip()  in text:
                return random.choice(part2)



def thinking():
    time.sleep(0.8)
    print("Thinking.",end="")
    time.sleep(0.8)
    print(".",end="")
    time.sleep(0.8)
    print(".",end="")
    time.sleep(0.8)
    print(".",end="")
    time.sleep(0.8)
    print(".")

    

def function(text):
    try:


        response = subprocess.run(
            ["ollama", "run", "gemma:2b", text],
            capture_output=True, text=True, encoding="utf-8", timeout=30
        )

        if response.returncode == 0:
            return response.stdout.strip()
        else:
            return "Sorry, I faced some problems while looking for the answer."

    except FileNotFoundError:
        return "Sorry, I couldn't reach my brain right now (Ollama). Try again later! 😢"
    except Exception as e:
        return f"Error: {str(e)}"


while True:
        with open("final_conversation.txt","a",encoding="utf-8") as file:
            file.write("\n===== New conversation =====\n")
            user=input(f"{name.title()}:").lower().strip()
        
            rude_answer=answers(user)
            finish_word=end(user)
            happpy_answer=happiness(user)
            sad_answer=sadness(user)
            angry_answer=angry(user)
            if not user:
                print("Bot:",random.choice(empty_sentences))
                continue
            if angry_answer:
                bot_answer=angry_answer
                thinking()
                print("Bot:",bot_answer)
                file.write(f"{name.title()}:{user}\nBot:{bot_answer}\n")
                continue
            
            if finish_word:
                bot_answer=finish_word
                thinking()
                print(f"Bot:{bot_answer}")
                file.write(f"{name.title()}:{user}\nBot:{bot_answer}\n")
                break
            if happpy_answer:
                bot_answer=happpy_answer
                thinking()
                print("Bot:",bot_answer)
                file.write(f"{name.title()}:{user}\nBot:{bot_answer}\n")
                continue
            if sad_answer:
                bot_answer=sad_answer
                thinking()
                print("Bot:",bot_answer)
                file.write(f"{name.title()}:{user}\nBot:{bot_answer}\n")
                continue
            if rude_answer:
                thinking()
                bot_answer=rude_answer
                print(f"Bot:{bot_answer}")
                file.write(f"{name.title()}:{user}\nBot:{bot_answer}\n")
                continue
            else:
                thinking()
                bot_answer=function(user)
                print("Bot:",bot_answer)
                file.write(f"{name.title()}:{user}\n Bot:{bot_answer}\n")