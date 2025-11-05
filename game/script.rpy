# The script of the game goes in this file.
define c = Character("Charlotte", color = "#F72AF5")
define m = Character("Michael", color = "#56D52A")
image ring = "Ring.png"
image The end = "The end.png"
# Small-right transform: positions a character at the right-hand side and scales them down.
# Use this by writing: show <char> <pose> at smallright
transform smallright:
    # Place at the right edge, anchored at the right/bottom corner.
    xpos 1.0
    xanchor 1.0
    ypos 1.0
    yanchor 1.0
    # Make the character smaller so they appear 'small' on the right.
    zoom 0.6
transform smallleft:
    xpos 0.0
    xanchor 0.0
    ypos 1.0
    yanchor 1.0
    zoom 0.6
label start:
    play sound "phone.mp3"
    scene ring
    pause 5.0
    show michael happy at smallright with dissolve 
    play music "sweet-acoustic-guitar-music-311691.mp3" fadein 1.0
    m "Oh great! Charlotte dear is calling me!"
    scene no
    show michael talking at smallright with dissolve 
    m "Hey Charlie! What's up?"
    c "Hi Mikey! I was wondering if you would like to go out for dinner tonight?"
    show michael sweet at smallright with dissolve 
    m "I'd love to!"
    show michael talking at smallright with dissolve 
    m "Wait... I've got an idea! What about I come over to your place and cook for you?"
    m "You'll just need to sit back and relax!"
    c "Aw Mikey, that's so sweet of you!"
    c "But... Since when have you been able to cook?"
    show michael com at smallright with dissolve
    m "Well, how hard can cooking for my date be?"
    m "Don't worry sweetie, what do you say?"
    menu:
        "Sure...?":
            jump cook
        "No thanks, I'd rather go out":
            jump more
    label cook:
        show michael talking at smallright with dissolve
        m "I knew you trust me! You won't regret it!"
        m "See you tonight babe!"
        m "I'll arrive at 6!"  
        show michael sweet at smallright with dissolve
        m "Love you!"
        c "Love you too! 6 p.m. sharp!"
        jump road
    label more:
        show michael sad at smallright with dissolve
        m "Charlie... You wound me!"
        m "You don't trust my cooking skills?!"
        m "You think I'll hurt you with my cooking?!"
        m "Fine! Be that way!!!!!!!"
        c "Mikey, come down will ya?"
        c "Fine, come to my place and cook for me then..."
        show michael com at smallright with dissolve
        m "That's more like it! You'll be glad that you let me come! I'll impress you!"
        c "Yeah yeah... See you at 6 sweetie."
        show michael sweet at smallright with dissolve
        m "Love you! 6 p.m. sharp!"
        jump road   
    label road:
        scene road with fade
        pause 5.0
        scene room with dissolve
        pause 2.0
        show michael happy at smallright with dissolve
        m "Darling, I'm here! Where are you?"
        m "Show yourself, love! I've decided what to cook for you!"
        hide michael happy with dissolve
        show happy charlotte at smallright with dissolve
        c "Oh hi Mikey! You're just in time!"
        hide happy charlotte with dissolve
        show michael happy at smallright with dissolve
        m "Of course! I wouldn't miss it for the world! Where's the kitchen?"
        hide michael happy with dissolve
        show happy charlotte at smallright with dissolve
        c "Oh see the door over there? The kitchen is through there."
        c "Be careful when cooking. Safety first."
        hide happy charlotte with dissolve
        show michael happy at smallright with dissolve
        m "Don't worry babe, I've got this!"
        m "You just sit on the couch over there and relax."
        m "I'll be making you a sandwich fist in no time!"
        hide michael happy with dissolve
        show happy charlotte at smallright with dissolve
        c "Okedoke! See you in a bit Mikey!"
        play sound "fire-sounds-356121.mp3" volume 3.0
        scene wait with fade
        pause 8.0
        scene room with fade
        pause 1.0
        play music "comedy-cartoon-funny-background-music-365347.mp3" fadein 1.0
        show sandwich at smallright with dissolve 
        m "Ta-da! Your sandwich is ready darling..."
        hide sandwich with dissolve
        show 1 charlotte at smallright with dissolve
        c "Umm... Mikey? You sure that's my sandwich?"
        c "It looks... unusual..."
        hide 1 charlotte with dissolve
        show sandwich at smallright with dissolve
        m "No worries love! It's only because... umm... I may have burnt it a little..."
        m "But I promise it's still edible!"
        hide sandwich with dissolve
        show 1 charlotte at smallright with dissolve
        c "Burnt...? Mike... ugh, fine... I'll try it..."
        hide 1 charlotte with dissolve
        scene level 1 with fade
        pause 1.0
        m "I'll go make a salade for you dear."
        c "Fine... At least you don't need to cook it..."
        scene wait with dissolve
        pause 2.0
        scene room with fade
        show salad at smallright with dissolve
        m "Here you go sweetheart! A nice fresh salade to go with your... umm... special sandwich."
        hide salad with dissolve
        show 2 charlotte at smallright with dissolve
        c "Ugh... Mikey... This salade is... how do I put this... quite awful..."
        c "How do you even mess up a salade? Why is this black?!"
        hide 2 charlotte with dissolve
        show salad at smallright with dissolve
        m "Hey Charlie, realx, it's not a big deal!"
        m "Just sit down and wait for your final dish! It'll be worth it, I promise!"
        scene level 2 with fade
        pause 1.0
        c "Final dish...? Whatever..."
        m "Don't worry love, I've got something special planned!"
        scene wait with dissolve
        pause 2.0
        scene room with fade
        show fish at smallright with dissolve
        m "Charlotte dear, your final dish is served!"
        m "But I might need a little help first..."
        m "Where is your fire extinguisher?"
        hide fish with dissolve
        play music "coldwar-offical-audio-112451.mp3" fadein 0.1
        play sound "alarm-429128.mp3"
        scene level 3
        pause 2.0
        show 3 charlotte at smallleft with dissolve
        c "Okay Michael Gagnon, this is getting rediculous!"
        c "What the hell is going on?"
        c "You truly are hopeless in the kitchen aren't you?"
        c "Then why did you insist on cooking for me?"
        c "We could have just gone out to dinner!"
        c "But now look at this mess!"
        play sound "angry-girl-144242.mp3"
        c "YOU TORCHED OUR DATE"
        c "Now Michael Gagnon, clean up this mess and get out of my sight!"
        hide 3 charlotte with dissolve
        scene run away with fade
        play sound "man-crying-3-184689.mp3"
        pause 3.5
        scene The end with fade
        
    # Stop any background music before playing the piano logo jingle so
    # the jingle isn't mixed with the track.
        stop music fadeout 1.0

        play sound "piano-logo-291915.mp3"
        pause 8.0
        return



    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    

    # This ends the game.

    return
