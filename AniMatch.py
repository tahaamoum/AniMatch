from tkinter import *
import requests
from PIL import Image, ImageTk
from io import BytesIO
import os
#Always look for animes.txt and ic.png next to this file
os.chdir(os.path.dirname(os.path.abspath(__file__)))
#Create window
root = Tk()
root.title("AniMatch")
root.geometry("650x850")
root.resizable(False, False)
#Function to raise frame if button was clicked
def show(frame):
    frame.tkraise()
curr = 0
recs = []
#Get the cover image from the Jikan API (written with help from AI)
image_cache = {}

def getting(name):
    if name in image_cache:
        return image_cache[name]
    try:
        res = requests.get("https://api.jikan.moe/v4/anime",
                           params={"q": name, "limit": 1}, timeout=10)
        print("Jikan search:", name, "->", res.status_code)
        if res.status_code != 200:
            return None
        data = res.json().get("data")
        if not data:
            print("No search results for", name)
            return None
        img_url = data[0]["images"]["jpg"]["image_url"]
        img_res = requests.get(img_url, timeout=10)
        print("Image download ->", img_res.status_code)
        if img_res.status_code != 200:
            return None
        img = Image.open(BytesIO(img_res.content)).convert("RGB")
        img = img.resize((80, 120), Image.LANCZOS)
        pic = ImageTk.PhotoImage(img)
        image_cache[name] = pic
        return pic
    except Exception as e:
        print("getting() failed:", repr(e))
        return None
#Show anime function
def showanime(frame):
    #Clear everything in the frame
    widgets = frame.winfo_children()
    for i in range(len(widgets)):
        widgets[i].destroy()
    for i in range(len(reco_labels1)):
        reco_labels1[i].destroy()
    reco_labels1.clear()
    #If no recommendations were found
    if len(recs) == 0:
        es = Label(frame, text="The animes that you entered aren't in our data file!", fg="white", bg="#0D0D0D")
        es.pack()
        es.place_forget()
        return
    name = recs[curr][0]
    gen = recs[curr][1]
    #Labels
    heading = Label(frame, text="Recommended Anime:", font=("Bahnschrift", 12, "bold"), fg="white", bg="#0D0D0D")
    heading.pack()
    li = Label(frame, text=name, fg="#E10600", bg="#0D0D0D", font=("Bahnschrift", 14, "bold"))
    li.pack(pady=5)
    ge = Label(frame, text="Genres: " + ", ".join(gen), fg="white", bg="#0D0D0D")
    ge.pack(pady=5)
    #Get image
    pic = getting(name)
    if pic != None:
        lbl = Label(frame, image=pic, bg="#0D0D0D")
        lbl.image = pic
        lbl.pack(pady=10)
    #Show image
    nav = Frame(frame, bg="#0D0D0D")
    nav.pack(pady=10)
    bo = Button(nav, text="← Previous", fg="white", bg="#E10600", command=lambda: prev(frame))
    bo.pack(side=LEFT, padx=10)
    bt = Button(nav, text="Next →", fg="white", bg="#E10600", command=lambda: next(frame))
    bt.pack(side=RIGHT, padx=10)
#Next button
def next(frame):
    global curr
    if len(recs) > 0:
        curr += 1
        if curr == len(recs):
            curr = 0
        showanime(frame)
#Previous button        
def prev(frame):
    global curr
    if len(recs) > 0:
        curr -= 1
        if curr < 0:
            curr = len(recs) - 1
        showanime(frame)

#Create Frames 
main = Frame(root, bg="#0D0D0D")
frame1 = Frame(root, bg="#0D0D0D")
frame2 = Frame(root, bg="#0D0D0D")
main.place(relwidth=1, relheight=1)
frame1.place(relwidth=1, relheight=1)
frame2.place(relwidth=1, relheight=1)
#App logo
try:
    icl = PhotoImage(file="ic.png")
    root.iconphoto(True, icl)
except:
    pass
#Main Frame Content
main.configure(bg="#0D0D0D")
title = Label(main,text="AniMatch",font=("Bahnschrift", 28, "bold"),fg ="#E10600",bg="#0D0D0D")
title.pack(pady=(20,10))
description = Label(main,text="Discover new anime based on what you've watched or the genres you love!",font=("Bahnschrift", 12),fg="white",bg="#0D0D0D",wraplength=550)
description.pack(pady=(0, 20))
#Open anime file
try:
    file = open("animes.txt", "r", encoding="utf-8")
    lines = file.readlines()
    file.close()
    #Create multidimensional list for anime
    genres = {}
    genre = []
    #Add stuff to the list
    for i in range(len(lines)):
        line = lines[i].strip()
        if line != "":
            parts = line.split(":", 1)
            g = parts[0].strip()
            names = parts[1].split(",")
            for j in range(len(names)):
                names[j] = names[j].strip()
            if g not in genres:
                genres[g] = names
                genre.append(g)
            else:
                genres[g].extend(names)
except:
    genres = {
    "Action": ["Attack on Titan","My Hero Academia","One Punch Man","Black Clover","Naruto","Bleach","Demon Slayer","Dragon Ball Z","Samurai Champloo","Sword Art Online","Jujutsu Kaisen","Fairy Tail","Gintama","Mob Psycho 100","Vinland Saga","Baki","Akame ga Kill","Fate/Stay Night","Fullmetal Alchemist","Hellsing Ultimate","Kill la Kill","Dororo","Boku no Hero Academia S2","Claymore","Dr. Stone"],
    "Comedy": ["Konosuba","Gintama","The Devil is a Part-Timer!","Grand Blue","Nichijou","Saiki Kusuo no Psi-nan","Kono Oto Tomare","Daily Lives of High School Boys","Haven't You Heard? I'm Sakamoto","Asobi Asobase","Ouran High School Host Club","Azumanga Daioh","Working!!","Baka and Test","Great Teacher Onizuka","Sakamoto desu ga?","The World God Only Knows","Is This a Zombie?","Detroit Metal City","Nozaki-kun","School Rumble","Gekkan Shoujo Nozaki-kun","Joshiraku","Seitokai Yakuindomo","Tonikaku Kawaii"],
    "Romance": ["Toradora!","Your Lie in April","Clannad","Kaguya-sama: Love is War","Fruits Basket","Lovely Complex","Golden Time","Nisekoi","ReLIFE","Ao Haru Ride","My Teen Romantic Comedy SNAFU","Horimiya","Snow White with the Red Hair","Blue Spring Ride","Say I Love You","Kimi ni Todoke","Maid Sama","Wolf Girl & Black Prince","Special A","Chocolate Underground","Faster Than a Kiss","True Tears","White Album 2","Kaichou wa Maid-sama","Nana"],
    "Fantasy": ["Re:Zero","Made in Abyss","No Game No Life","The Rising of the Shield Hero","Overlord","The Ancient Magus' Bride","Fairy Tail","Fate/Zero","Fate/Stay Night","Black Clover","Magi: The Labyrinth of Magic","The Seven Deadly Sins","Konosuba","Grimgar","That Time I Got Reincarnated as a Slime","Sword Art Online","How Not to Summon a Demon Lord","Log Horizon","Goblin Slayer","Akashic Records of Bastard Magic Instructor","Wise Man's Grandchild","DanMachi","The World's Finest Assassin","Arifureta","Jobless Reincarnation"],
    "Horror": ["Tokyo Ghoul","Another","Parasyte","Higurashi","Elfen Lied","Shiki","School Days","Corpse Party","High-Rise Invasion","Yamishibai","Perfect Blue","Ghost Hunt","Blood-C","Ajin","Gantz","Deadman Wonderland","Hellsing Ultimate","When They Cry","Junji Ito Collection","Monogatari Series","I Am a Hero","Devilman Crybaby","Kabaneri of the Iron Fortress","Coppelion","Overlord (dark scenes)"],
    "Mystery": ["Death Note","Erased","Steins;Gate","The Perfect Insider","Psycho-Pass","Monster","Zetsuen no Tempest","Paranoia Agent","Terror in Resonance","Ghost in the Shell","Case Closed","The Millionaire Detective","Gosick","Mirai Nikki","Baccano!","Durarara!!","Kara no Kyoukai","Kokoro Connect","Another","Hyouka","Umineko no Naku Koro ni","Marmalade Boy","Rampo Kitan","Tantei Opera Milky Holmes","Occultic;Nine","Zodiac War"],
    "Sci-Fi": ["Steins;Gate","Psycho-Pass","Cowboy Bebop","Planetes","Ghost in the Shell","Ergo Proxy","Aldnoah.Zero","Sidonia no Kishi","Gundam 00","Neon Genesis Evangelion","Time of Eve","Parasyte","Texhnolyze","Dennou Coil","The Big O","Expelled from Paradise","Eureka Seven","Knights of Sidonia","Zegapain","RahXephon","Blue Gender","Erased (sci-fi twist)","Vivy","Beatless","Macross Frontier","Akudama Drive"],
    "Psychological": ["Death Note","Paranoia Agent","Erased","Psycho-Pass","Perfect Blue","Monster","Kaiji","Paprika","Black Lagoon","Welcome to the NHK","Serial Experiments Lain","Texhnolyze","The Tatami Galaxy","Shinsekai Yori","Future Diary","Zankyou no Terror","Higurashi","Owarimonogatari","Devilman Crybaby","Welcome to the Ballroom","Paranoia Agent 2","Bokurano","Kaiji 2","Akagi","Death Parade","Ghost Hound"],
    "Sports": ["Haikyuu!!","Kuroko's Basketball","Yuri on Ice","Free!","Ace of Diamond","Prince of Tennis","Ping Pong the Animation","Initial D","Major","Run with the Wind","Baby Steps","Hajime no Ippo","Days","All Out!!","One Outs","Big Windup!","Rokudenashi Blues","Diamond no Ace Second Season","Welcome to the Ballroom","Hanebado!","Cheer Boys!!","Tsurune","Air Gear","Sk8 the Infinity","Blue Lock"],
    "Adventure": ["Naruto","One Piece","Fullmetal Alchemist","Attack on Titan","Fairy Tail","Bleach","Sword Art Online","Black Clover","Dragon Ball Z","Re:Zero","Hunter x Hunter","Gintama","Made in Abyss","Magi","Seven Deadly Sins","Akame ga Kill","Fate/Stay Night","Log Horizon","Overlord","DanMachi","Jobless Reincarnation","Berserk","Claymore","Dororo","Vinland Saga"]
    }

    genre = ["Action","Comedy","Romance","Fantasy","Horror","Mystery","Sci-Fi","Psychological","Sports","Adventure"]

#Show frames if button was clicked
def recommend_by_previous():
    show(frame1)

def recommend_by_genre():
    show(frame2)
#Buttons
btn1 = Button(main,text="Find Similar to What I’ve Watched",font=("Bahnschrift", 14, "bold"),fg="white",bg="#E10600",width=32,height=2,command=recommend_by_previous)
btn2 = Button(main,text="Find Anime by Favorite Genres",font=("Bahnschrift", 14, "bold"),fg="white",bg="#E10600",width=32,height=2,command=recommend_by_genre)
btn1.pack(pady=10)
btn2.pack(pady=10)
#Spacer for beautiful design
spacer = Frame(main, height=20, bg="#0D0D0D")
spacer.pack(expand=True, fill="both")
#Logo at the bottom
logo = Image.open("ic.png")
logo = logo.resize((80,80))
logo = ImageTk.PhotoImage(logo)
logo_label = Label(main, image=logo, bg="#0D0D0D")
logo_label.pack()
#Footer text at the bottom
footer = Label(main, text="Your next favorite anime is just one click away.",font=("Bahnschrift", 10, "italic"),fg="#B3B3B3",bg="#0D0D0D")
footer.pack(side="bottom", pady=5)

# Frame1
tit = Label(frame1, text="Enter Anime You've Watched", font=("Bahnschrift", 20, "bold"), fg="#E10600", bg="#0D0D0D")
tit.pack(pady=20)
desc = Label(frame1, text="Type the names of anime you've watched (comma-separated) for recommendations.", font=("Bahnschrift", 14), fg="white", bg="#0D0D0D", wraplength=550, justify="center")
desc.pack(pady=(0,20))
#Entry so the user can enter animes
entry = Frame(frame1, bg="#0D0D0D")
entry.pack(pady=10)
anime = Entry(entry, font=("Bahnschrift", 12), width=40, bg="#1A1A1A", fg="white", insertbackground="white")
anime.pack(side="left", padx=(0,10))

watched = []
#Frame in frame
reco1 = Frame(frame1, bg="#0D0D0D")
reco1.pack(pady=20)
added_labels1 = []
reco_labels1 = []
#Function for Add Button
def add():
    # Clear old recommendation labels
    for i in range(len(reco_labels1)):
        reco_labels1[i].destroy()
    reco_labels1.clear()
    #Starting a new list, so clear the last recommendation
    if len(watched) == 0:
        widgets = reco1.winfo_children()
        for i in range(len(widgets)):
            widgets[i].destroy()
    missing = []
    names = anime.get().split(",")
    for i in range(len(names)):
        name = names[i].strip()
        if name == "":
            continue
        # Check if anime already added
        exists = False
        for j in range(len(watched)):
            if watched[j] == name:
                exists = True
                break
        if exists:
            continue
        # Check if anime exists in your data
        found_in_data = False
        gnames = list(genres.keys())
        for j in range(len(gnames)):
            g = gnames[j]
            animes = genres[g]
            for k in range(len(animes)):
                if animes[k].strip().lower() == name.lower():
                    found_in_data = True
                    break
            if found_in_data:
                break
        if found_in_data:
            watched.append(name)
            label = Label(reco1, text="- " + name, font=("Bahnschrift", 12), fg="white", bg="#0D0D0D")
            label.pack(anchor="w", padx=50)
            added_labels1.append(label)
        else:
            missing.append(name)
    #Tell the user which anime weren't found
    if len(missing) > 0:
        label = Label(reco1, text="Not in our list: " + ", ".join(missing), font=("Bahnschrift", 12), fg="#E10600", bg="#0D0D0D", wraplength=550)
        label.pack(anchor="w", padx=50)
        reco_labels1.append(label)
    anime.delete(0, END)

bu = Button(entry, text="Add", font=("Bahnschrift", 12, "bold"), fg="white", bg="#E10600", command=add)
bu.pack(side="left")
#show recommendations based on anime function
def show_reco():
    global recs, curr, watched
    #Add anything still typed in the box, and stop if none of it was found
    if anime.get().strip() != "":
        add()
        if len(watched) == 0:
            return
    for i in range(len(reco_labels1)):
        reco_labels1[i].destroy()
    reco_labels1.clear()
    recs = []
    curr = 0

    #If the user doesnt enter anything
    if len(watched) == 0:
        # If user didnt enter anything, show all animes one by one
        allanimes = []
        gnames = list(genres.keys())
        for i in range(len(gnames)):
            g = gnames[i]
            animes = genres[g]
            limit = min(5, len(animes))
            for j in range(limit):
                allanimes.append([animes[j], [g]])

        if len(allanimes) == 0:
            label = Label(reco1, text="No anime data found!", font=("Bahnschrift", 12), fg="white", bg="#0D0D0D")
            label.pack()
            reco_labels1.append(label)
            return
        recs = allanimes
        curr = 0
        showanime(reco1)
        return

    match = []
    gnames = list(genres.keys())

    # Normalize watched list for case-insensitive and trimmed comparison
    normalized_watched = []
    for i in range(len(watched)):
        normalized_watched.append(watched[i].strip().lower())

    # find related anime by genres
    for i in range(len(watched)):
        a = watched[i]
        normalized_a = a.strip().lower()
        for j in range(len(gnames)):
            g = gnames[j]
            animes = genres[g]

            # check if current anime belongs to this genre
            found = False
            for k in range(len(animes)):
                if animes[k].strip().lower() == normalized_a:
                    found = True
                    break

            # if it does, add other animes from same genre
            if found == True:
                for m in range(len(animes)):
                    b = animes[m]
                    normalized_b = b.strip().lower()

                    # skip if already watched
                    skip = False
                    for n in range(len(normalized_watched)):
                        if normalized_watched[n] == normalized_b:
                            skip = True
                            break
                    if skip == True:
                        continue

                    # check if anime already exists in matches
                    exist = False
                    for x in range(len(match)):
                        if match[x][0].strip().lower() == normalized_b:
                            same = False
                            for y in range(len(match[x][1])):
                                if match[x][1][y] == g:
                                    same = True
                                    break
                            if same == False:
                                match[x][1].append(g)
                            exist = True
                            break

                    if exist == False:
                        match.append([b, [g]])
                        
    if len(match) == 0:
        wow = Label(frame1, text="The animes that you entered aren't in our data file!",font=("Bahnschrift", 12), fg="white", bg="#0D0D0D")
        wow.pack(pady=(0, 10))
        watched.clear()
        return
    else:
        #Find the max matches
        for i in range(len(match) - 1):
            for j in range(i + 1, len(match)):
                if len(match[j][1]) > len(match[i][1]):
                    temp = match[i]
                    match[i] = match[j]
                    match[j] = temp
        #Find the limit
        limit = min(5, len(match))
        recs = match
        curr = 0
        showanime(reco1)
    #Clear old variables and labels
    watched.clear()
    for i in range(len(added_labels1)):
        added_labels1[i].destroy()
    added_labels1.clear()
sh = Button(frame1, text="Show Recommendations", font=("Bahnschrift", 12, "bold"), fg="white", bg="#E10600", width=20, command=show_reco)
sh.pack(pady=10)
back = Button(frame1, text="Back", font=("Bahnschrift", 12, "bold"), fg="white", bg="#E10600", width=10, command=lambda: show(main))
back.pack(pady=10)

# Frame2
title = Label(frame2, text="Select Your Favorite Genres", font=("Bahnschrift", 18, "bold"),fg="#E10600", bg="#0D0D0D")
title.pack(pady=(20, 5))
desc = Label(frame2, text="Choose one or more genres below and get anime recommendations!",font=("Bahnschrift", 12), fg="white", bg="#0D0D0D")
desc.pack(pady=(0, 10))

checkboxes = []
states = []
#Checkbox of genres
for i in range(len(genre)):
    states.append(False)
    def toggle(i=i):
        states[i] = not states[i]
    check = Checkbutton(frame2, text=genre[i], font=("Bahnschrift", 12),fg="white", bg="#0D0D0D", selectcolor="#0D0D0D", command=toggle)
    check.pack(anchor="w", padx=50)
    checkboxes.append(check)

reco2 = Frame(frame2, bg="#0D0D0D")
reco2.pack(pady=20)
labels2 = []
#show recommendations based on genre function
def show_recommendations():
    global recs, curr
    match = []
    for i in range(len(labels2)):
        labels2[i].destroy()
    labels2.clear()
    #Find checked checkboxes
    selected = []
    for i in range(len(genre)):
        if states[i] == True:
            selected.append(genre[i])
    #If no checkbox is clicked
    if len(selected) == 0:
        label = Label(reco2, text="Please select at least one genre!", font=("Bahnschrift", 12), fg="white", bg="#0D0D0D")
        label.pack()
        labels2.append(label)
        return
    #Find matches for selected genres
    match_list = []
    for i in range(len(selected)):
        g = selected[i]
        animes = genres[g]
        for j in range(len(animes)):
            a = animes[j]

            found = False
            for k in range(len(match_list)):
                if match_list[k][0] == a:
                    match_list[k][1].append(g)
                    found = True
                    break

            if found == False:
                match_list.append([a, [g]])
    
    #Add to the list
    for i in range(len(match_list)):
        match_list[i].append(len(match_list[i][1]))  
    #Manual algorithm sorting
    for i in range(len(match_list) - 1):
        for j in range(i + 1, len(match_list)):
            if match_list[j][2] > match_list[i][2]:
                temp = match_list[i]
                match_list[i] = match_list[j]
                match_list[j] = temp

    recs = match_list
    curr = 0
    showanime(reco2)

Button(frame2, text="Show Recommendations", font=("Bahnschrift", 12, "bold"), fg="white", bg="#E10600", width=20, command=show_recommendations).pack(pady=10)
Button(frame2, text="Back", font=("Bahnschrift", 12, "bold"), fg="white", bg="#E10600", width=10, command=lambda: show(main)).pack(pady=10)
show(main)
root.mainloop()
